import sys
from pathlib import Path
from typing import Optional
from shoeshine.config import Config


class TermColor:
    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    RESET = "\033[0m"


def color_text(text, color):
    if sys.stdout.isatty():
        return f"{color}{text}{TermColor.RESET}"
    return text


def warning(msg):
    print(color_text(f"WARNING {msg}", TermColor.YELLOW), file=sys.stderr)


def error(msg):
    print(color_text(f"ERROR {msg}", TermColor.RED), file=sys.stderr)


def interactive_edit_mode(config: Config, config_file: Optional[Path] = None):
    """
    Simple terminal-based interactive editor for Config.
    Allows adding/removing replacements and toggling options.
    """
    print("Entering interactive config editor. Type 'help' for commands.")
    while True:
        cmd = input("> ").strip().lower()
        if cmd in ("quit", "exit"):
            if config_file:
                config.save(config_file)
                print(f"Config saved to {config_file}")
            break
        elif cmd == "help":
            print("Commands: add, remove, toggle, list, save, quit")
        elif cmd.startswith("add "):
            try:
                _, key, value = cmd.split(maxsplit=2)
                config.add_replacement(key, value)
                print(f"Added replacement: {key} -> {value}")
            except ValueError:
                print("Usage: add <key> <value>")
        elif cmd.startswith("remove "):
            _, key = cmd.split(maxsplit=1)
            config.remove_replacement(key)
            print(f"Removed replacement with key: {key}")
        elif cmd.startswith("toggle "):
            _, option, val = cmd.split(maxsplit=2)
            if val.lower() in ("true", "1", "yes"):
                val_bool = True
            elif val.lower() in ("false", "0", "no"):
                val_bool = False
            else:
                print("Value must be true/false")
                continue
            try:
                config.toggle_option(option, val_bool)
                print(f"Toggled {option} -> {val_bool}")
            except KeyError:
                print(f"Unknown option: {option}")
        elif cmd == "list":
            print("Replacements:")
            for r in config.replacements:
                print(f"  {r.key} -> {r.value} ({', '.join(r.tags)})")
            print("Options:")
            for k, v in config.options.items():
                print(f"  {k}: {v}")
        elif cmd.startswith("save"):
            if config_file:
                config.save(config_file)
                print(f"Config saved to {config_file}")
            else:
                print("No config file path provided, cannot save.")
        else:
            print(f"Unknown command: {cmd}")
