# Shoeshine

<!--![PyPI - Version](https://img.shields.io/pypi/v/shoeshine)--->
<!--![License](https://img.shields.io/pypi/l/shoeshine)--->

Text post-processing tool for filtering and replacing symbols from LLM outputs.

Helps get rid of strange whitespace, hyphens, quotation marks and emojis etcetera, so they don't appear in your work after copy-pasting.

This is a work in progress and contributions are welcomed. API changes are to be expected

## Features

- Applies defined default or user-defined replacements and cleanup rules to LLM text output (or any other text).
- Supports piping for streaming output and an edit mode to add rules.
- Reads configuration from a JSON config file (~/.shoeshine/config.json) containing user-editable replacement rules and tests as well as toggleable application options.
- Tests (input and expected output examples) for the filtering can be added, to verify replacement rules work as you expect.

## Installation

`pip install shoeshine`

## Examples

```python
>>> from shoeshine.processor import process_text
>>> from shoeshine.config import Config
>>> cfg = Config.from_default()
>>> process_text("Hello 😊", cfg)
'Hello :)\\n'
```
<!--
Read text from stdin and output to stdout

`  $ echo "Hello 😊 " | shoeshine`

Filter input text interactively

`  $ shoeshine -i 'Hello 😊 '`

Create/modify a custom config interactively

`  $ shoeshine -i -c ~/.shoeshine/my-config.json 'Hello 😊 '`

Specify an alternative, custom config file to use

`  $ shoeshine -c ~/.shoeshine/my-config.json`

Run the tests contained in a config file.

` $ shoeshine -c ~/.shoeshine/config.json --test`
--->