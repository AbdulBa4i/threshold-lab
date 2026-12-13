"""Model evaluation exercises for Threshold Lab."""
from models import TestCase


def exercise(name, code, title, summary, description, starter, examples, hints):
    return dict(
        id=name, title=title, track="ML: Model evaluation", track_code=code,
        difficulty="Easy" if code == "ML-101" else "Medium", summary=summary,
        description=description, starter_code=starter,
        constraints=["Use Python without external packages.", "Run in linear time."],
        test_cases=[TestCase(description=label, call=name+args, expected=value)
                    for label, args, value in examples],
        hints={i: dict(title=t, guidance=g, question=q)
               for i, (t, g, q) in enumerate(hints, 1)},
    )


LESSONS = {
    "confusion_counts": exercise(
        "confusion_counts", "ML-101", "Count classification errors",
        "Check a binary classifier at a chosen threshold.",
        """### Classify each case
Scores and labels have equal length. A score at or above the threshold predicts 1. Each true label is 0 or 1.
### Return value
Return [true positives, false positives, false negatives, true negatives]. For empty inputs return four zeros.""",
        """def confusion_counts(scores, labels, threshold):
    tp = fp = fn = tn = 0
    for score, label in zip(scores, labels):
        # Count this case in exactly one group.
        pass
    return [tp, fp, fn, tn]
""",
        [
            ("One of each outcome", "([90, 55, 35, 10], [1, 0, 1, 0], 50)", [1, 1, 1, 1]),
            ("Exactly on the cutoff", "([50, 50, 50], [0, 1, 0], 50)", [1, 2, 0, 0]),
            ("Missed positives", "([4, 5, 8], [1, 1, 0], 90)", [0, 0, 2, 1]),
            ("No observations", "([], [], 40)", [0, 0, 0, 0]),
        ],
        [
            ("Decide first", "Classify the score before checking the label.", "Which side includes equality?"),
            ("False alarms", "A positive prediction can still be wrong.", "Which label makes it a false positive?"),
            ("Check the total", "Each observation changes one counter.", "Do the counts add up to the sample size?"),
        ],
    ),
    "precision_recall": exercise(
        "precision_recall", "ML-102", "Precision and recall",
        "Calculate two rates from a confusion matrix.",
        """### Measure the trade-off
Given nonnegative true positive, false positive and false negative counts, return [precision, recall] as fractions rounded to three decimal places with round(). Use 0 for a rate with an empty denominator.
### Example
Two correct flags, one false alarm and two missed cases give [0.667, 0.5].""",
        """def precision_recall(tp, fp, fn):
    # Handle each denominator separately.
    return [0, 0]
""",
        [
            ("Different denominators", "(2, 1, 2)", [0.667, 0.5]),
            ("Perfect predictions", "(5, 0, 0)", [1, 1]),
            ("No flags", "(0, 0, 4)", [0, 0]),
            ("No positives", "(0, 3, 0)", [0, 0]),
        ],
        [
            ("Precision", "Start with cases the model flagged.", "How many flags were correct?"),
            ("Recall", "Look at all actual positives.", "Which positives did the model miss?"),
            ("Empty groups", "Check both denominators before dividing.", "What happens when all counts are zero?"),
        ],
    ),
}

BOUNDARIES = {
    "confusion_counts": [
        ("Zero cutoff", "([0, 1], [1, 0], 0)", [1, 1, 0, 0]),
        ("Upper boundary", "([99, 100, 99], [1, 0, 1], 100)", [0, 1, 2, 0]),
        ("All negative", "([1, 2, 3], [0, 0, 0], 4)", [0, 0, 0, 3]),
    ],
    "precision_recall": [
        ("Empty sample", "(0, 0, 0)", [0, 0]),
        ("No misses", "(1, 6, 0)", [0.143, 1]),
        ("No false alarms", "(2, 0, 5)", [1, 0.286]),
    ],
}
