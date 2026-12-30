# 03 · Policy search

Answer refund questions with cited passages. **Passed.** [Demo and acceptance output](EVIDENCE.md)

[Implementation](demo.py) · [Acceptance source](test_demo.py) · [Portfolio](https://ceyit-amine.github.io/Portfolio/#portfolio)

## Architecture

~~~mermaid
flowchart LR
    N0["Question"] --> N1["TF IDF"] --> N2["Ranked passages"] --> N3["Extract"]
~~~

## Installation and usage

Use Python 3.11 or later with the standard library. No packages to install. Run commands from this folder. 

### Windows PowerShell

~~~powershell
# Demo
python demo.py

# Acceptance
python -m unittest -v
~~~

### Linux / WSL

~~~bash
# Demo
python3 demo.py

# Acceptance
python3 -m unittest -v
~~~


## Lab exercise

Ask “damaged photo” and “weather”. Add a fifth paragraph to policy.json and see which rankings change.

**Acceptance goal** — measure recall at one and abstain on unrelated text. The execution record contains the commands, terminal output and exit codes.

## What I learned

Cosine similarity normalizes passage length. A stable key binds each extract to its source and the evaluation isolates retrieval quality.

## Security and limitations

This is extractive RAG with a sentence template and four labeled queries. It cannot infer synonyms or evaluate free-form generation. Use fictional policies.

## Attribution

[DataTalksClub/llm-zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp#readme) is the learning reference. This is an independent exercise with original source and fixtures. Upstream content remains under its own terms.
