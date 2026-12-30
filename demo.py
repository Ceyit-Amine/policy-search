from collections import Counter
from math import log, sqrt
from pathlib import Path
import json
import re
import sys

DOCS = json.loads(Path(__file__).with_name("policy.json").read_text())
CASES = {"damaged photo": "R2", "card refund timing": "R3",
         "return window unopened": "R1", "digital download": "R4"}


def words(text):
    return Counter(re.findall("[a-z]+", text.lower()))


BAGS = {key: words(value) for key, value in DOCS.items()}


def vector(bag):
    weights = {w: n * log((1 + len(BAGS)) / (1 + sum(w in b for b in BAGS.values())))
               for w, n in bag.items()}
    norm = sqrt(sum(x*x for x in weights.values())) or 1
    return {w: x/norm for w, x in weights.items()}


def retrieve(question):
    q = vector(words(question))
    scores = [(sum(q.get(w, 0)*v for w, v in vector(b).items()), k)
              for k, b in BAGS.items()]
    return [k for score, k in sorted(scores, reverse=True) if score > 0]


def answer(question):
    hits = retrieve(question)
    if not hits:
        return "No evidence."
    key = hits[0]
    return f"According to [{key}], {DOCS[key]}"


def recall():
    return sum(retrieve(q)[:1] == [k] for q, k in CASES.items()) / len(CASES)


if __name__ == "__main__":
    print(answer(" ".join(sys.argv[1:]) or "damaged parcel"))
    print("Recall@1", recall())
