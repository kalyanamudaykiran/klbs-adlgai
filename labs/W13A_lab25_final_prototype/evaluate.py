"""Test the assistant on every question and save the results: python evaluate.py"""
import glob
import os
import re
import pandas as pd
from rag import NOT_FOUND, answer, build_index, chunk, read_pdf

pieces = chunk([p for f in sorted(glob.glob("policies/*.pdf")) for p in read_pdf(f, os.path.basename(f))])
index = build_index(pieces)
tests = pd.read_csv("test_questions.csv").fillna("")


def passes(text, expected):
    refused = NOT_FOUND.lower() in text.lower()
    if expected == "NOT_FOUND":
        return refused
    return not refused and any(re.search(r"\b" + re.escape(e) + r"\b", text, re.I) for e in expected.split("|"))


tests["answer"] = [answer(q, index, pieces)[0] for q in tests["question"]]
tests["pass"] = [passes(a, e) for a, e in zip(tests["answer"], tests["expected"])]
tests.to_csv("results.csv", index=False)
known = tests["expected"] != "NOT_FOUND"
print(f"Answered correctly: {tests.loc[known, 'pass'].sum()} of {known.sum()}")
print(f"Correctly said 'not found': {tests.loc[~known, 'pass'].sum()} of {(~known).sum()}")
print("Now read results.csv yourself. Word matching misses some errors.")
