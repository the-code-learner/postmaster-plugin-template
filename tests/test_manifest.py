import pathlib
import unittest

try:
    import yaml
except ImportError:
    yaml = None

ROOT = pathlib.Path(__file__).resolve().parents[1]

@unittest.skipIf(yaml is None, "Install PyYAML for manifest validation")
class PluginManifestTests(unittest.TestCase):
    def test_namespaced_manifest(self):
        with (ROOT / "plugin.yaml").open(encoding="utf-8") as fh:
            data = yaml.safe_load(fh)
        assert data["id"] == "com.example.hello"
        assert data["plugin_api"] == 1
        assert data["permissions"] == []
        assert data["mcp_tools"][0]["name"].startswith("com_example_hello__")
        assert data["webgui"][0]["route"].startswith("/dashboard/plugins/com.example.hello/")
if __name__=="__main__":unittest.main()
