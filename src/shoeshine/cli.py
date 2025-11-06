import sys
import argparse
from pathlib import Path
from shoeshine.config import Config, DEFAULT_CONFIG_DICT
from shoeshine.processor import process_text
from shoeshine.interactive import interactive_edit_mode

DEFAULT_CONFIG_FILEPATH = Path.home() / ".shoeshine" / "config.json"


def run_tests(config, processor):
    failed = 0
    for i, test in enumerate(config.tests, 1):
        result = processor(test.input)
        if result != test.expected:
            failed += 1
            print(
                f"[FAIL] Test {i}:\n  Input: {test.input}\n  Expected: {test.expected}\n  Got: {result}"
            )
    print(f"Tests completed: {len(config.tests)} total, {failed} failed.")


def main():
    parser = argparse.ArgumentParser(description="LLM text post-processing tool.")
    parser.add_argument("-c", "--config", type=Path, default=DEFAULT_CONFIG_FILEPATH)
    parser.add_argument("-e", "--edit", action="store_true")
    parser.add_argument("-t", "--test", action="store_true")
    args = parser.parse_args()

    if args.config.exists():
        config = Config.load(args.config)
    else:
        config = Config.from_default()

    if args.edit:
        interactive_edit_mode(config, args.config)
        return

    if args.test:
        run_tests(config, lambda text: process_text(text, config))
        return

    try:
        for line in sys.stdin:
            sys.stdout.write(process_text(line, config))
            sys.stdout.flush()
    except KeyboardInterrupt:
        pass
