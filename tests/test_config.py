import unittest
from pathlib import Path
from shoeshine.config import Config


class TestConfig(unittest.TestCase):
    def test_load_default_config(self):
        cfg = Config.from_default()
        self.assertTrue(len(cfg.replacements) > 0)
        self.assertIn("ascii_only", cfg.options)

    def test_save_and_reload(self):
        cfg = Config.from_default()
        tmp = Path("test_config.json")
        cfg.save(tmp)
        reloaded = Config.load(tmp)
        self.assertEqual(len(cfg.replacements), len(reloaded.replacements))
        tmp.unlink()


if __name__ == "__main__":
    unittest.main()
