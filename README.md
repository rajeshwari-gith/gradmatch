# GradMatch

SE 413/513 – Software Testing, Track B
Rajeshwari Galugu and Sai Nishith Jangili

GradMatch helps students plan for graduate school. Students enter their degree, field, GPA,
home state and budget, and the app shows the programs they can afford and their chance of
getting in. The data is stored in a SQLite database.

Live app: https://gradmatch-app.streamlit.app

## Project files

- `app.py` – the web page
- `programs.py` – program search, yearly cost and admission chance
- `database.py` – the SQLite database
- `data/gradmatch.db` – the program data
- `tests/` – the tests, one folder per testing technique

## Install

`python -m pip install -r requirements.txt`

## Run the app

`python -m streamlit run app.py`

## Run the tests

`python -m pytest -v`

With coverage:

`python -m pytest --cov=app --cov=programs --cov=database --cov-branch`

The test plan and defect log are in `TEST_PLAN.md`.
