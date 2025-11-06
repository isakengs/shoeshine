import unittest
from shoeshine.config import Config
from shoeshine.processor import process_text

class TestProcessor(unittest.TestCase):
    def test_basic_replacement(self):
        cfg = Config.from_default()
        result = process_text("Hello “World”!", cfg)
        self.assertIn('"World"', result)

    def test_ascii_option(self):
        cfg = Config.from_default()
        cfg.toggle_option("ascii_only", True)
        result = process_text("Hello 😊", cfg)
        self.assertNotIn("😊", result)

if __name__ == "__main__":
    unittest.main()