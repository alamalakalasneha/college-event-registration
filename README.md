# College Event Registration System

A small Python example demonstrating student event registration and CI with GitHub Actions.

## Project structure

```text
college_event_registration/
├── event_app.py
├── test_event_app.py
├── README.md
└── .github/
    └── workflows/
        └── python-ci.yml
```

## Run locally

```bash
python -m pip install pytest ruff
ruff check .
pytest -q
```

## GitHub Actions

The workflow runs on every push and pull request. It checks code style with Ruff
and runs the unit test with pytest.

Push this project to a GitHub repository to see the actual run under the Actions tab.
