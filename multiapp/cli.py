"""Command-line interface for MultiApp Toolkit."""

from __future__ import annotations

import argparse
import getpass
import json
import os
import sys
from pathlib import Path

from multiapp.manager import CATEGORIES, Tool, ToolManager
from multiapp.secrets import get_nvidia_api_key, remove_nvidia_api_key, set_nvidia_api_key


APP_HOME = Path.home() / ".multiapp-toolkit"
CONFIG_PATH = APP_HOME / "config.json"
TOOLS_DIR = APP_HOME / "tools"
BUILTIN_DIR = Path(__file__).parent / "builtin_tools"


def _manager() -> ToolManager:
    return ToolManager(TOOLS_DIR, BUILTIN_DIR)


def _read_config() -> dict:
    try:
        config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        if isinstance(config, dict):
            return config
    except (OSError, json.JSONDecodeError):
        pass
    return {"user_name": "", "app_name": "MultiApp", "categories": [], "enabled_tools": []}


def _save_config(config: dict) -> None:
    APP_HOME.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")


def _ask(prompt: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    answer = input(f"{prompt}{suffix}: ").strip()
    return answer or default


def _select_numbers(prompt: str, options: list[tuple[str, str]]) -> set[str]:
    for index, (key, label) in enumerate(options, start=1):
        print(f"  {index}. {label} ({key})")
    answer = input(f"{prompt} (numbers separated by commas, or 'all'): ").strip().lower()
    if answer == "all":
        return {key for key, _ in options}
    selected = set()
    for value in answer.split(","):
        value = value.strip()
        if value.isdigit() and 1 <= int(value) <= len(options):
            selected.add(options[int(value) - 1][0])
    return selected


def setup() -> None:
    config = _read_config()
    tools = _manager().list_tools()
    print("\nMultiApp Toolkit setup")
    print("A local-first home for the tools you choose.\n")
    config["user_name"] = _ask("What is your name", config.get("user_name", ""))
    config["app_name"] = _ask("Name your toolkit", config.get("app_name", "MultiApp"))

    print("\nChoose categories to include:")
    categories = _select_numbers("Categories", list(CATEGORIES.items()))
    available = [tool for tool in tools if tool.category in categories]
    print("\nChoose the tools to enable:")
    selected = _select_numbers("Tools", [(tool.id, f"{tool.name}: {tool.description}") for tool in available])
    config["categories"] = sorted(categories)
    config["enabled_tools"] = sorted(selected)
    _save_config(config)
    print(f"\nSetup complete. Welcome, {config['user_name']}.")
    print(f"Your toolkit '{config['app_name']}' is ready with {len(selected)} tool(s).")


def _print_tools(tools: list[Tool], enabled: set[str]) -> None:
    for category, label in CATEGORIES.items():
        matching = [tool for tool in tools if tool.category == category]
        if not matching:
            continue
        print(f"\n{label}")
        for tool in matching:
            state = "enabled" if tool.id in enabled else "disabled"
            source = "built-in" if tool.built_in else "installed"
            print(f"  {tool.id:<22} {tool.name} [{state}, {source}]")
            print(f"  {'':<22} {tool.description}")


def _run_tool(tool_id: str) -> None:
    config = _read_config()
    if tool_id not in config.get("enabled_tools", []):
        raise ValueError(f"Tool '{tool_id}' is not enabled. Run 'setup' to choose your tools.")
    print(f"Running {tool_id}...\n")
    _manager().run(tool_id)


def _install(source: str) -> None:
    print("Python tools can run code with the same permissions as your account.")
    print("Only install a tool from a source you trust.")
    if input("Continue with installation? [y/N]: ").strip().lower() != "y":
        print("Installation cancelled.")
        return
    tool = _manager().install(source)
    config = _read_config()
    config["enabled_tools"] = sorted(set(config.get("enabled_tools", [])) | {tool.id})
    config["categories"] = sorted(set(config.get("categories", [])) | {tool.category})
    _save_config(config)
    print(f"Installed and enabled {tool.name} ({tool.id}).")


def _remove(tool_id: str) -> None:
    if _manager().remove(tool_id):
        config = _read_config()
        config["enabled_tools"] = [item for item in config.get("enabled_tools", []) if item != tool_id]
        _save_config(config)
        print(f"Removed {tool_id}.")
    else:
        raise ValueError(f"'{tool_id}' is not an installed user tool.")


def _manage_key(action: str, provider: str) -> None:
    if provider != "nvidia":
        raise ValueError("Only the NVIDIA provider is supported for key management right now.")
    if action == "set":
        api_key = getpass.getpass("NVIDIA API key (input hidden): ").strip()
        confirmation = getpass.getpass("Confirm NVIDIA API key: ").strip()
        if not api_key:
            raise ValueError("The NVIDIA API key cannot be empty.")
        if api_key != confirmation:
            raise ValueError("The NVIDIA API keys did not match; nothing was saved.")
        set_nvidia_api_key(api_key)
        print("NVIDIA API key saved in the OS credential store.")
    elif action == "status":
        api_key = get_nvidia_api_key()
        if api_key:
            source = "environment variable" if os.environ.get("NVIDIA_API_KEY") else "OS credential store"
            print(f"NVIDIA API key: configured ({source}).")
        else:
            print("NVIDIA API key: not configured.")
    elif action == "remove":
        if input("Remove the NVIDIA API key from the OS credential store? [y/N]: ").strip().lower() != "y":
            print("Removal cancelled.")
            return
        if remove_nvidia_api_key():
            print("NVIDIA API key removed from the OS credential store.")
        else:
            print("No NVIDIA API key was stored in the OS credential store.")


def _interactive() -> None:
    if not CONFIG_PATH.exists():
        setup()
    config = _read_config()
    greeting = f"Hello, {config['user_name']}. " if config.get("user_name") else ""
    while True:
        print(f"\n{greeting}{config.get('app_name', 'MultiApp')} Toolkit")
        print("1. List tools   2. Run a tool   3. Install a tool   4. Remove a tool   5. Setup   6. AI API keys   0. Exit")
        choice = input("> ").strip()
        try:
            if choice == "1":
                _print_tools(_manager().list_tools(), set(_read_config().get("enabled_tools", [])))
            elif choice == "2":
                _run_tool(input("Tool id: ").strip())
            elif choice == "3":
                _install(input("Local .py path or HTTPS URL: ").strip())
            elif choice == "4":
                _remove(input("Tool id: ").strip())
            elif choice == "5":
                setup()
            elif choice == "6":
                action = input("NVIDIA key: 1 set, 2 status, 3 remove, 0 cancel: ").strip()
                key_actions = {"1": "set", "2": "status", "3": "remove"}
                if action in key_actions:
                    _manage_key(key_actions[action], "nvidia")
            elif choice == "0":
                return
            else:
                print("Choose one of the listed options.")
        except (ValueError, OSError, RuntimeError) as error:
            print(f"Error: {error}", file=sys.stderr)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="multiapp", description="A local-first toolkit for your Python tools.")
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("setup", help="Choose your name, categories, and enabled tools")
    commands.add_parser("list", help="List available and enabled tools")
    run_parser = commands.add_parser("run", help="Run an enabled tool")
    run_parser.add_argument("tool_id")
    install_parser = commands.add_parser("install", help="Install a local .py tool or HTTPS-hosted tool")
    install_parser.add_argument("source")
    remove_parser = commands.add_parser("remove", help="Remove an installed user tool")
    remove_parser.add_argument("tool_id")
    keys_parser = commands.add_parser("keys", help="Manage provider API keys")
    key_actions = keys_parser.add_subparsers(dest="key_action", required=True)
    for action in ("set", "status", "remove"):
        key_parser = key_actions.add_parser(action)
        key_parser.add_argument("provider", choices=("nvidia",))
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    try:
        if args.command is None:
            _interactive()
        elif args.command == "setup":
            setup()
        elif args.command == "list":
            config = _read_config()
            _print_tools(_manager().list_tools(), set(config.get("enabled_tools", [])))
        elif args.command == "run":
            _run_tool(args.tool_id)
        elif args.command == "install":
            _install(args.source)
        elif args.command == "remove":
            _remove(args.tool_id)
        elif args.command == "keys":
            _manage_key(args.key_action, args.provider)
    except (ValueError, OSError, RuntimeError) as error:
        parser.exit(1, f"multiapp: error: {error}\n")


if __name__ == "__main__":
    main()