# Unit Testing
Practice examples for independent lab work. Open this folder in VS Code.

Install: `python -m pip install -r requirements.txt`

Run commands from the root folder:

| Task | Application | Tests |
|---|---|---|
| 1 | `python Task1/grade.py` | `python -m unittest discover -s Task1 -v` |
| 2 | `python -m streamlit run Task2/app.py` | `python -m unittest discover -s Task2 -v` |
| 3 | `python -m streamlit run Task3/app.py` | `python -m unittest discover -s Task3 -v` |

Demo login: admin / 12345 (not production authentication).
Task 2 runs one test method with seven subtests. Task 3 is a sample billing application, not an existing project refactor. Stop Streamlit with Ctrl+C.
