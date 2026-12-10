"""Discovery and management for Python tools installed in MultiApp."""

from __future__ import annotations

import ast
import importlib.util
import re
import shutil
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path


CATEGORIES = {
    "security": "Security & Hacking (authorized use)",
    "ai-tools": "AI Tools",
    "binary": "Binary Transformers",
    "launcher": "App Launcher",
    "ai-integrations": "AI Integrations",
}
MAX_PLUGIN_BYTES = 512 * 1024
_TOOL_ID = re.compile(r"^[a-z][a-z0-9-]{1,48}$")


class _HttpsRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urllib.parse.urlparse(newurl).scheme != "https":
            raise ValueError("Tool download redirected away from HTTPS.")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


@dataclass(frozen=True)
class Tool:
    id: str
    name: str
    category: str
    description: str
    path: Path
    built_in: bool


def read_manifest(path: Path) -> dict[str, str]:
    """Read and validate a plugin's literal TOOL manifest without importing it."""
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except (OSError, SyntaxError, UnicodeError) as error:
        raise ValueError(f"Cannot read a valid Python tool: {error}") from error

    manifest_node = None
    has_run = False
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == "run":
            has_run = True
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "TOOL" for target in node.targets
        ):
            manifest_node = node.value
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.target.id == "TOOL":
            manifest_node = node.value

    if not has_run or manifest_node is None:
        raise ValueError("A tool must define a literal TOOL manifest and a run() function.")
    try:
        manifest = ast.literal_eval(manifest_node)
    except (ValueError, TypeError) as error:
        raise ValueError("TOOL must be a literal dictionary; executable manifest code is not allowed.") from error

    required = {"id", "name", "category", "description"}
    if not isinstance(manifest, dict) or not required.issubset(manifest):
        raise ValueError("TOOL must contain id, name, category, and description fields.")
    if any(not isinstance(manifest[key], str) for key in required):
        raise ValueError("All TOOL fields must be strings.")
    if not _TOOL_ID.fullmatch(manifest["id"]):
        raise ValueError("Tool id must be 2-49 lowercase letters, numbers, or hyphens and start with a letter.")
    if manifest["category"] not in CATEGORIES:
        raise ValueError(f"Unknown category: {manifest['category']}")
    if not manifest["name"].strip() or not manifest["description"].strip():
        raise ValueError("Tool name and description cannot be empty.")
    return {key: manifest[key] for key in required}


class ToolManager:
    def __init__(self, tools_dir: Path, builtin_dir: Path):
        self.tools_dir = tools_dir
        self.builtin_dir = builtin_dir

    def list_tools(self) -> list[Tool]:
        tools: dict[str, Tool] = {}
        for directory, built_in in ((self.builtin_dir, True), (self.tools_dir, False)):
            if not directory.is_dir():
                continue
            for path in sorted(directory.glob("*.py")):
                try:
                    manifest = read_manifest(path)
                except ValueError:
                    continue
                tools[manifest["id"]] = Tool(**manifest, path=path, built_in=built_in)
        return sorted(tools.values(), key=lambda tool: (tool.category, tool.name.casefold()))

    def install(self, source: str) -> Tool:
        """Install a local Python file or an HTTPS-hosted Python tool."""
        is_remote = "://" in source
        parsed = urllib.parse.urlparse(source)
        staging_path = None
        if is_remote:
            if parsed.scheme != "https" or not parsed.netloc:
                raise ValueError("Remote tools must be downloaded over HTTPS.")
            try:
                request = urllib.request.Request(source, headers={"User-Agent": "MultiApp-Toolkit/0.1"})
                opener = urllib.request.build_opener(_HttpsRedirectHandler())
                with opener.open(request, timeout=15) as response:
                    if urllib.parse.urlparse(response.geturl()).scheme != "https":
                        raise ValueError("Tool download redirected away from HTTPS.")
                    content = response.read(MAX_PLUGIN_BYTES + 1)
            except (OSError, urllib.error.URLError) as error:
                raise ValueError(f"Could not download tool: {error}") from error
            if len(content) > MAX_PLUGIN_BYTES:
                raise ValueError("Tool file exceeds the 512 KiB size limit.")
            filename = Path(urllib.parse.unquote(parsed.path)).name
            if not filename.endswith(".py"):
                raise ValueError("Tool download URL must point to a .py file.")
            self.tools_dir.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(prefix=".download-", dir=self.tools_dir, delete=False) as staging:
                staging.write(content)
                staging_path = Path(staging.name)
            source_path = staging_path
        else:
            source_path = Path(source).expanduser().resolve()
            if source_path.suffix != ".py" or not source_path.is_file():
                raise ValueError("Choose an existing Python tool file (.py).")
            if source_path.stat().st_size > MAX_PLUGIN_BYTES:
                raise ValueError("Tool file exceeds the 512 KiB size limit.")
            self.tools_dir.mkdir(parents=True, exist_ok=True)

        try:
            manifest = read_manifest(source_path)
            if any(tool.id == manifest["id"] and tool.path != source_path for tool in self.list_tools()):
                raise ValueError(f"A tool with id '{manifest['id']}' is already installed.")
            destination = self.tools_dir / f"{manifest['id']}.py"
            if source_path != destination:
                shutil.copyfile(source_path, destination)
            return Tool(**manifest, path=destination, built_in=False)
        finally:
            if staging_path is not None:
                staging_path.unlink(missing_ok=True)

    def remove(self, tool_id: str) -> bool:
        for tool in self.list_tools():
            if tool.id == tool_id and not tool.built_in:
                tool.path.unlink()
                return True
        return False

    def run(self, tool_id: str) -> None:
        tool = next((item for item in self.list_tools() if item.id == tool_id), None)
        if tool is None:
            raise ValueError(f"Tool '{tool_id}' is not installed.")
        spec = importlib.util.spec_from_file_location(f"multiapp_plugin_{tool.id}", tool.path)
        if spec is None or spec.loader is None:
            raise ValueError(f"Could not load tool '{tool.id}'.")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        runner = getattr(module, "run", None)
        if not callable(runner):
            raise ValueError(f"Tool '{tool.id}' does not expose a callable run().")
        runner()