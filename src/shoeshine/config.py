import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import asdict

from shoeshine.models import Replacement, TestCase

DEFAULT_CONFIG_DICT = {
    "options": {
        "ascii_only": False,
        "strip_trailing_whitespace": True,
    },
    "replacements": [
        {"key": "“", "value": "\"", "timestamp": None, "tags": ["quotes"]},
        {"key": "”", "value": "\"", "timestamp": None, "tags": ["quotes"]},
        {"key": "‘", "value": "'", "timestamp": None, "tags": ["quotes"]},
        {"key": "’", "value": "'", "timestamp": None, "tags": ["quotes"]},
        {"key": "—", "value": "-", "timestamp": None, "tags": ["dash"]},
        {"key": "–", "value": "-", "timestamp": None, "tags": ["dash"]},
        {"key": "…", "value": "...", "timestamp": None, "tags": ["ellipsis"]},
        {"key": "™", "value": "(TM)", "timestamp": None, "tags": ["trademark"]},
        {"key": "®", "value": "(R)", "timestamp": None, "tags": ["trademark"]},
        {"key": "©", "value": "(C)", "timestamp": None, "tags": ["copyright"]},
        {"key": "°", "value": "deg", "timestamp": None, "tags": ["symbols"]},
        {"key": "±", "value": "+/-", "timestamp": None, "tags": ["symbols"]},
        {"key": "×", "value": "x", "timestamp": None, "tags": ["symbols"]},
        {"key": "÷", "value": "/", "timestamp": None, "tags": ["symbols"]},
        {"key": "→", "value": "->", "timestamp": None, "tags": ["arrows"]},
        {"key": "←", "value": "<-", "timestamp": None, "tags": ["arrows"]},
        {"key": "↔", "value": "<->", "timestamp": None, "tags": ["arrows"]},
        {"key": "😊", "value": ":)", "timestamp": None, "tags": ["emoji"]},
        {"key": "🙂", "value": ":)", "timestamp": None, "tags": ["emoji"]},
        {"key": "😄", "value": ":)", "timestamp": None, "tags": ["emoji"]},
        {"key": "😃", "value": ":)", "timestamp": None, "tags": ["emoji"]},
        {"key": "😅", "value": "haha", "timestamp": None, "tags": ["emoji"]},
        {"key": "😂", "value": "haha", "timestamp": None, "tags": ["emoji"]},
        {"key": "🤣", "value": "hahaha", "timestamp": None, "tags": ["emoji"]},
        {"key": "😢", "value": ":'(", "timestamp": None, "tags": ["emoji"]},
        {"key": "😭", "value": ":'(", "timestamp": None, "tags": ["emoji"]},
        {"key": "❤️", "value": "<3", "timestamp": None, "tags": ["emoji", "heart"]},
        {"key": "💖", "value": "<33", "timestamp": None, "tags": ["emoji", "heart"]},
        {"key": "\u00A0", "value": " ", "timestamp": None, "tags": ["whitespace"]},
        {"key": "\u200B", "value": "", "timestamp": None, "tags": ["whitespace"]},
        {"key": "\u202F", "value": " ", "timestamp": None, "tags": ["whitespace"]},
    ],
    "tests": [
        {"input": "Hello from “config.json” tests! 😊       ", "expected": "Hello from \"config.json\" tests! :)\n"}
    ]
}


class Config:
    def __init__(
        self,
        replacements: List[Replacement] = None,
        options: Dict[str, bool] = None,
        tests: List[TestCase] = None,
    ):
        self.replacements = replacements or []
        self.options = options or {}
        self.tests = tests or []

    @classmethod
    def from_default(cls, *, tags: Optional[List[str]] = None) -> "Config":
        replacements = [
            Replacement(**r)
            for r in DEFAULT_CONFIG_DICT["replacements"]
            if tags is None or any(tag in tags for tag in r.get("tags", []))
        ]
        tests = [TestCase(**t) for t in DEFAULT_CONFIG_DICT.get("tests", [])]
        return cls(
            replacements=replacements,
            options=DEFAULT_CONFIG_DICT.get("options", {}).copy(),
            tests=tests,
        )

    @classmethod
    def load(cls, filepath: Path) -> "Config":
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            print(f"Warning: Config file not found at {filepath}, using defaults.")
            return cls.from_default()
        except json.JSONDecodeError as e:
            print(
                f"Warning: Config file at {filepath} is invalid JSON ({e}), using defaults."
            )
            return cls.from_default()

        replacements = [Replacement(**r) for r in data.get("replacements", [])]
        tests = [TestCase(**t) for t in data.get("tests", [])]
        options = data.get("options", {}).copy()
        return cls(replacements, options, tests)

    def save(self, path: Path):
        data = {
            "replacements": [asdict(r) for r in self.replacements],
            "options": self.options.copy(),
            "tests": [asdict(t) for t in self.tests],
        }

        def custom_dump(obj):
            import json

            if isinstance(obj, list) and all(isinstance(e, dict) for e in obj):
                return (
                    "[\n"
                    + ",\n".join("  " + json.dumps(e, ensure_ascii=False) for e in obj)
                    + "\n]"
                )
            return json.dumps(obj, ensure_ascii=False, indent=2)

        with open(path, "w", encoding="utf-8") as f:
            f.write("{\n")
            for i, (k, v) in enumerate(data.items()):
                f.write(f'  "{k}": {custom_dump(v)}')
                f.write(",\n" if i < len(data) - 1 else "\n")
            f.write("}\n")

    def add_replacement(self, key: str, value: str, tags: Optional[List[str]] = None):
        if tags is None:
            tags = []
        self.replacements.append(
            Replacement(
                key=key, value=value, timestamp=datetime.now().isoformat(), tags=tags
            )
        )

    def remove_replacement(self, key: str):
        self.replacements = [r for r in self.replacements if r.key != key]

    def toggle_option(self, option: str, value: bool):
        if option not in self.options:
            raise KeyError(f"Unknown option: {option}")
        self.options[option] = value
