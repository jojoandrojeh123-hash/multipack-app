# Contributing

Thanks for helping improve MultiApp Toolkit.

## Development setup

MultiApp uses Python 3.10 or newer. Install the project and its credential-store dependency before running it.

```powershell
python -m pip install -e .
python -m unittest discover -s tests -v
python -m multiapp --help
```

## Adding a tool

Add one Python file under `multiapp/builtin_tools/`. Each tool must expose a literal `TOOL` dictionary with `id`, `name`, `category`, and `description`, plus a `run()` function. Use one of the category IDs defined in `multiapp/manager.py`. Keep tools focused, document any file or network access in the description, and never include credentials.

## Pull requests

- Explain the problem and the behavior change.
- Include or update focused tests.
- Keep changes scoped and avoid committing local configuration, credentials, or downloaded plugins.
- Confirm the unit test workflow passes before requesting review.