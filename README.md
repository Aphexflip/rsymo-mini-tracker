# rsymo-mini-tracker

A small personal task tracker CLI. Stores tasks in a local JSON file. Uses only the Python standard library.

## Install

No install needed beyond Python 3.8+.

```bash
python -m pip install -r requirements.txt   # only for tests
```

## Run

```bash
python rsymo_mini_tracker.py add "buy milk"
python rsymo_mini_tracker.py list
python rsymo_mini_tracker.py done 1
python rsymo_mini_tracker.py delete 1
```

Override storage file with `RSYMO_TRACKER_FILE=/path/to/file.json`.

## Tests

```bash
pytest tests.py -v
```

## GitHub prep

On your machine:

```bash
git init
git add .
git commit -m "Initial rsymo mini tracker"
# Then create a repo on GitHub and:
git remote add origin https://github.com/YOURUSER/rsymo-mini-tracker.git
git push -u origin main
```
