# Threshold Lab | Machine learning evaluation in Python

**Abdul Bari Siddiqia** · [GitHub](https://github.com/AbdulBa4i)

Explore how a classification threshold changes false alarms and missed predictions, then implement the metrics in Python.

A shop flags five orders for possible delays. Three of those orders arrive late, and one late order slips through. How good was the prediction?

The [threshold explorer](frontend/metrics.html) lets you move the cutoff across 12 fictional orders. At 50, precision is 60% (three of five flags were correct) and recall is 75% (three of four delays were caught). Try 33 to catch the fourth delay and see how many extra orders need checking.

![Threshold explorer at a score of 50](docs/screenshots/threshold-lab.png)

## Try it locally

Use Python 3.12 or 3.13. In the repository directory, run the following commands on macOS or Linux.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --app-dir backend --host 127.0.0.1 --port 8000
```

On Windows, activate the environment with `.venv\Scripts\Activate.ps1` in PowerShell.

Open the [explorer](http://127.0.0.1:8000/metrics.html) and follow either exercise link into the editor.

1. [Count the outcomes](http://127.0.0.1:8000/?exercise=confusion_counts) asks you to build a confusion matrix. Pay attention to scores exactly at the cutoff.
2. [Calculate the rates](http://127.0.0.1:8000/?exercise=precision_recall) asks you to handle missing predictions and empty groups.

Run the examples, then try the extra boundary tests. The studio also has ten Python challenges from TarkAI, a code flowchart and a review queue.

Keep the server on localhost and run only code you trust. The runner starts a Python subprocess with a timeout and can access local resources. Drafts stay in the browser and submissions go into `backend/tark_data.db`.

## Tests

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m playwright install chromium
# With the local server running
python tests/browser_metrics.py http://127.0.0.1:8000
```

## My contributions

I added the interactive threshold explorer and two [Python exercises](backend/evaluation.py) to an existing Python learning studio. I wrote hints and tests for edge cases such as a score equal to the cutoff or a classifier that flags nothing. I also added browser checks and updated progress tracking to use the size of the exercise library.

The underlying studio and code analysis tools retain their [MIT license](LICENSE).
