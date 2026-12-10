import tempfile
import unittest
from pathlib import Path

from multiapp.manager import ToolManager, read_manifest


VALID_TOOL = '''TOOL = {
    "id": "sample-tool",
    "name": "Sample Tool",
    "category": "ai-tools",
    "description": "A small test plugin.",
}

def run():
    return None
'''


class ToolManagerTests(unittest.TestCase):
    def test_reads_manifest_without_importing_plugin(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "sample.py"
            path.write_text(VALID_TOOL, encoding="utf-8")

            manifest = read_manifest(path)

        self.assertEqual(manifest["id"], "sample-tool")

    def test_rejects_executable_manifest(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "bad.py"
            path.write_text(VALID_TOOL.replace('"sample-tool"', 'make_id()'), encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "literal dictionary"):
                read_manifest(path)

    def test_installs_and_removes_local_tool(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "downloaded.py"
            source.write_text(VALID_TOOL, encoding="utf-8")
            manager = ToolManager(root / "installed", root / "builtins")

            installed = manager.install(str(source))

            self.assertEqual(installed.id, "sample-tool")
            self.assertEqual([tool.id for tool in manager.list_tools()], ["sample-tool"])
            self.assertTrue(manager.remove(installed.id))
            self.assertEqual(manager.list_tools(), [])

    def test_rejects_unknown_category(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "bad.py"
            path.write_text(VALID_TOOL.replace('"ai-tools"', '"unknown"'), encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "Unknown category"):
                read_manifest(path)

    def test_listing_does_not_execute_plugin_code(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            plugin = root / "plugin.py"
            plugin.write_text(
                "from pathlib import Path\n"
                + VALID_TOOL
                + "\nPath(__file__).with_suffix('.marker').write_text('loaded', encoding='utf-8')\n",
                encoding="utf-8",
            )
            manager = ToolManager(root / "installed", root / "builtins")
            marker = root / "installed" / "sample-tool.marker"
            manager.install(str(plugin))

            manager.list_tools()
            self.assertFalse(marker.exists())
            manager.run("sample-tool")
            self.assertEqual(marker.read_text(encoding="utf-8"), "loaded")


if __name__ == "__main__":
    unittest.main()