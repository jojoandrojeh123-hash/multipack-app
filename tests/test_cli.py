import json
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from multiapp import cli


class SetupTests(unittest.TestCase):
    def test_setup_saves_profile_categories_and_selected_tools(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            with (
                patch.object(cli, "APP_HOME", root),
                patch.object(cli, "CONFIG_PATH", root / "config.json"),
                patch.object(cli, "TOOLS_DIR", root / "tools"),
                patch("builtins.input", side_effect=["Ari", "Desk", "all", "all"]),
            ):
                cli.setup()

            config = json.loads((root / "config.json").read_text(encoding="utf-8"))

        self.assertEqual(config["user_name"], "Ari")
        self.assertEqual(config["app_name"], "Desk")
        self.assertEqual(len(config["categories"]), 5)
        self.assertEqual(len(config["enabled_tools"]), 5)


class NvidiaKeyTests(unittest.TestCase):
    @patch("multiapp.cli.set_nvidia_api_key")
    @patch("multiapp.cli.getpass.getpass", side_effect=["secret-value", "secret-value"])
    def test_set_saves_hidden_confirmed_key(self, mocked_getpass, mocked_save):
        output = io.StringIO()
        with redirect_stdout(output):
            cli._manage_key("set", "nvidia")

        mocked_save.assert_called_once_with("secret-value")
        self.assertNotIn("secret-value", output.getvalue())
        self.assertEqual(mocked_getpass.call_count, 2)

    @patch("multiapp.cli.get_nvidia_api_key", return_value="secret-value")
    def test_status_never_prints_key(self, mocked_get_key):
        output = io.StringIO()
        with redirect_stdout(output):
            cli._manage_key("status", "nvidia")

        mocked_get_key.assert_called_once_with()
        self.assertIn("configured", output.getvalue())
        self.assertNotIn("secret-value", output.getvalue())


if __name__ == "__main__":
    unittest.main()