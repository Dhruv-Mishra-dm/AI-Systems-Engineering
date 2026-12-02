# AI-Systems-Engineering

My daily Python practice on the way to AI engineering. Each folder is one day's work, kept as I wrote it, including the first attempts.

## What's here

| Day | Files | What I practised |
|---|---|---|
| 1 | `basics.py`, `data_structure.py`, `hour1_task.py` | Variables, control flow, lists and dictionaries |
| 1 | `api_test.py` | Calling the GitHub REST API with `requests` and reading the JSON |
| 1 | `leet_code_question_217.py` | LeetCode 217, Contains Duplicate, with a hash set in O(n) |
| 2 | `safety.py` | Functions, exception handling and safe division |
| 2 | `persistence.py` | Writing records to CSV with `csv.DictWriter` |
| 2 | `github_pipeline.py` | A small pipeline: fetch a GitHub user, handle 404s and network errors, save the result to CSV |
| 2 | `242leet_code_question.py` | LeetCode 242, Valid Anagram, with character counts in O(n) |

## Running it

Python 3.10 or newer, plus `requests`:

```bash
pip install requests
python Day2/github_pipeline.py
```

The pipeline asks for a GitHub username and writes `github_stats.csv` (ignored by git).
