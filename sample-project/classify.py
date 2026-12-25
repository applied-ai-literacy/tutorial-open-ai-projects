"""Suggest a category for a museum object from its description.

The program learns which words go with which category from
object_descriptions.csv. The descriptions are invented for practice.

Run it with:  python3 classify.py
It needs Python 3.8 or later and nothing else.
"""

import csv
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).with_name("object_descriptions.csv")
IGNORE = {"a", "along", "and", "around", "at", "in", "of", "the", "with"}


def words(text):
    return [w for w in re.findall(r"[a-z]+", text.lower()) if w not in IGNORE]


def train(rows):
    """Count how often each word appears in each category."""
    counts, totals = defaultdict(Counter), Counter()
    for row in rows:
        counts[row["category"]].update(words(row["description"]))
        totals[row["category"]] += 1
    return counts, totals


def predict(model, text):
    """Return the most likely category (a method called naive Bayes)."""
    counts, totals = model
    vocabulary = {word for counter in counts.values() for word in counter}

    def score(category):
        size = sum(counts[category].values()) + len(vocabulary)
        known = [w for w in words(text) if w in vocabulary]
        return math.log(totals[category]) + sum(
            math.log((counts[category][w] + 1) / size) for w in known
        )

    return max(sorted(totals), key=score)


def main():
    with DATA.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    # Test each description with a model that has not seen it.
    correct = 0
    for row in rows:
        others = [other for other in rows if other is not row]
        guess = predict(train(others), row["description"])
        correct += guess == row["category"]
        if guess != row["category"]:
            print(f"Wrong: {row['description']}")
            print(f"       guessed {guess}, should be {row['category']}")

    print(f"Correct: {correct} of {len(rows)}")

    example = "Clay bowl with a painted rim"
    print(f"Example: {example} -> {predict(train(rows), example)}")


if __name__ == "__main__":
    main()
