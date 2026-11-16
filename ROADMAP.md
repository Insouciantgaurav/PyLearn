# Python for AI Engineering: 45-Day Roadmap

**Dates:** Mon 2 Nov to Wed 16 Dec 2026
**Time:** 2 hours on weekdays, 3-4 hours on weekends (about 108 hours in total)
**Goal:** Write solid Python, work with data, build LLM applications, and finish with a deployed-style portfolio project.

## How to use this roadmap

- **Do one day at a time.** Each day has one topic and one thing to build, and you write all the code yourself.
- **Weekday session (2 hours):** 20 minutes learning the idea, 80 minutes building, 20 minutes testing and review.
- **Weekend session (3-4 hours):** a bigger topic or a mini project.
- **A day is done when** the program runs, you have tried a bad input, and you can explain the code out loud.
- **Save your work** in a folder for each phase, using names like `day01_times_table.py`, and commit it to Git at the end of each day.
- **If you miss a day,** continue from the next unticked day and let the dates slide. Don't try to do two days at once. Use the weekends to catch up.
- **Tick a day** by changing `[ ]` to `[x]`, or tell your teacher and it will be ticked for you.

## Phase 1: Core Python (Days 1-21)

### Week 1: Loops and data structures

- [x] **Day 1 · Mon 2 Nov · 2h · `for` loops and `range()`.** First install `requests` if you have not already. *Build:* a times-table printer for any number.
- [ ] **Day 2 · Tue 3 Nov · 2h · `while`, `break`, `continue`.** *Build:* a number-guessing game that counts attempts.
- [ ] **Day 3 · Wed 4 Nov · 2h · Strings: methods, slicing, f-strings.** *Build:* a text cleaner that trims, lowercases and removes punctuation, the same first step used on text for AI.
- [ ] **Day 4 · Thu 5 Nov · 2h · Lists: indexing, methods, looping.** *Build:* a marks tracker that reports the highest, lowest and average.
- [ ] **Day 5 · Fri 6 Nov · 2h · Tuples, sets, list comprehensions.** *Build:* a tool that finds the unique words in two paragraphs and the words they share.
- [ ] **Day 6 · Sat 7 Nov · 3-4h · Dictionaries and nested data.** *Build:* a word-frequency counter that shows the top 10 words in a paragraph.
- [ ] **Day 7 · Sun 8 Nov · 3-4h · Mini project 1.** *Build:* a command-line quiz game with questions stored in a list of dictionaries, plus scoring and a results summary. Set up Git and push it to GitHub.

### Week 2: Functions, files and errors

- [ ] **Day 8 · Mon 9 Nov · 2h · Functions: parameters, return values, defaults.** *Build:* rewrite your `SimpleCalculator.py` logic using functions.
- [ ] **Day 9 · Tue 10 Nov · 2h · `*args`, `**kwargs`, scope, type hints, docstrings.** *Build:* a small library of text-helper functions, fully type-hinted.
- [ ] **Day 10 · Wed 11 Nov · 2h · Modules, packages, `pip`, virtual environments.** Revisit why `operator.py` caused trouble. *Build:* a project with its own virtual environment, your helpers in a module, and a `requirements.txt`.
- [ ] **Day 11 · Thu 12 Nov · 2h · Files: `with`, reading and writing, `pathlib`.** *Build:* a notes app that keeps notes between runs.
- [ ] **Day 12 · Fri 13 Nov · 2h · JSON and CSV.** *Build:* a tool that reads a CSV of sales, calculates totals and saves a JSON report.
- [ ] **Day 13 · Sat 14 Nov · 3-4h · Errors: `try/except`, `raise`, logging, the VS Code debugger.** *Build:* make your calculator and age calculator impossible to crash with bad input.
- [ ] **Day 14 · Sun 15 Nov · 3-4h · Mini project 2.** *Build:* an expense tracker with add, list, delete and monthly summary commands, saved to JSON, split into modules, and handling bad input.

### Week 3: Professional Python

- [ ] **Day 15 · Mon 16 Nov · 2h · Classes, objects, `__init__`, methods.** *Build:* a `BankAccount` class with deposits, withdrawals and rules.
- [ ] **Day 16 · Tue 17 Nov · 2h · Inheritance, composition, special methods.** *Build:* a `Document` base class with `TextDocument` and `CsvDocument` versions, the kind of design document loaders use.
- [ ] **Day 17 · Wed 18 Nov · 2h · Dataclasses and Pydantic validation.** *Build:* a validator that accepts good user records and clearly reports bad ones.
- [ ] **Day 18 · Thu 19 Nov · 2h · HTTP, REST APIs, `requests`, API keys in `.env`.** *Build:* finish your `currencyConverter.py` so it uses the live rate and handles network failures.
- [ ] **Day 19 · Fri 20 Nov · 2h · Decorators and generators.** *Build:* a retry decorator for failing calls, and a generator that reads a large file in chunks.
- [ ] **Day 20 · Sat 21 Nov · 3-4h · `async`/`await`, `asyncio`, `httpx`.** *Build:* fetch 10 URLs one at a time and then concurrently, and compare the times.
- [ ] **Day 21 · Sun 22 Nov · 3-4h · `pytest` and mini project 3.** *Build:* a weather or news command-line tool with an API client class, Pydantic models, error handling and tests.

## Phase 2: Data and machine learning basics (Days 22-30)

### Week 4: Data tools

- [ ] **Day 22 · Mon 23 Nov · 2h · NumPy: arrays, shape, indexing, vectorising.** *Build:* a student-marks analysis with no Python loops, then time it against a loop version.
- [ ] **Day 23 · Tue 24 Nov · 2h · NumPy maths: dot product, norms, cosine similarity.** *Build:* a similarity function that ranks small sample vectors, the core idea behind embeddings.
- [ ] **Day 24 · Wed 25 Nov · 2h · Jupyter and pandas: DataFrames, loading, selecting, filtering.** *Build:* answer 10 questions about a real CSV dataset.
- [ ] **Day 25 · Thu 26 Nov · 2h · pandas: missing data, `groupby`, merging.** *Build:* clean a messy dataset and combine it with a second table.
- [ ] **Day 26 · Fri 27 Nov · 2h · Matplotlib charts.** *Build:* four charts that each answer a question about your dataset.
- [ ] **Day 27 · Sat 28 Nov · 3-4h · Mini project 4.** *Build:* a full data analysis of a public dataset, as a notebook that states its findings.
- [ ] **Day 28 · Sun 29 Nov · 3-4h · scikit-learn: train/test split, linear regression, error metrics.** *Build:* a house-price predictor, comparing it with always guessing the average.

### Week 5, start: Classification and neural networks

- [ ] **Day 29 · Mon 30 Nov · 2h · Classification, precision, recall, F1.** *Build:* a spam classifier using TF-IDF, and explain which of its mistakes matter most.
- [ ] **Day 30 · Tue 1 Dec · 2h · Neural network concepts and PyTorch tensors.** *Build:* a tiny network trained on a simple dataset, tracking its loss as it learns.

## Phase 3: LLM applications (Days 31-40)

You'll need an LLM API key from a provider such as Anthropic or OpenAI, which usually costs a small amount, or you can run a free local model with Ollama.

- [ ] **Day 31 · Wed 2 Dec · 2h · LLM basics: tokens, context, temperature, your first API call.** *Build:* a command-line tool that sends a question and prints the answer and tokens used.
- [ ] **Day 32 · Thu 3 Dec · 2h · System prompts, conversation history, streaming.** *Build:* a chatbot that remembers the conversation and streams its replies.
- [ ] **Day 33 · Fri 4 Dec · 2h · Structured output with Pydantic.** *Build:* a tool that extracts invoice details from messy text into validated JSON.
- [ ] **Day 34 · Sat 5 Dec · 3-4h · Tool calling.** *Build:* an assistant that can use your calculator and currency converter as tools.
- [ ] **Day 35 · Sun 6 Dec · 3-4h · Embeddings and vector search with Chroma.** *Build:* a semantic search over your own notes that finds matches by meaning.
- [ ] **Day 36 · Mon 7 Dec · 2h · RAG part 1: loading and chunking documents.** *Build:* a pipeline that turns a PDF into chunks stored in a vector database.
- [ ] **Day 37 · Tue 8 Dec · 2h · RAG part 2: retrieve, then generate, with citations.** *Build:* a document Q&A tool that says which source it used and admits when it doesn't know.
- [ ] **Day 38 · Wed 9 Dec · 2h · Evaluating LLM apps.** *Build:* a test set of 15 questions that scores your RAG tool, then improve one setting and compare the scores.
- [ ] **Day 39 · Thu 10 Dec · 2h · Agents: the loop, tools, stopping conditions.** *Build:* a small research agent written without a framework, with a step limit.
- [ ] **Day 40 · Fri 11 Dec · 2h · FastAPI: endpoints, Pydantic models, automatic docs.** *Build:* an API that serves your chatbot.

## Phase 4: Capstone (Days 41-45)

**Project: Document Q&A Assistant.** Users upload documents, ask questions and get cited answers. It should use RAG, one tool, an API, a simple UI, tests and Docker.

- [ ] **Day 41 · Sat 12 Dec · 3-4h · Plan and build the core.** *Build:* the project structure, plus document upload, chunking, storage and retrieval.
- [ ] **Day 42 · Sun 13 Dec · 3-4h · Complete the app.** *Build:* cited answers, the tool, a FastAPI backend and a Streamlit UI.
- [ ] **Day 43 · Mon 14 Dec · 2h · Docker basics.** *Build:* a Dockerfile, so the whole app runs from one command.
- [ ] **Day 44 · Tue 15 Dec · 2h · Quality.** *Build:* `pytest` tests, an evaluation run with real scores, and logging.
- [ ] **Day 45 · Wed 16 Dec · 2h · Portfolio and interview prep.** *Build:* a README with a diagram and demo, then practise explaining your design choices out loud.

## Portfolio at the end

1. Expense tracker (Python fundamentals)
2. API client with tests (professional Python)
3. Data analysis notebook (pandas)
4. Spam classifier (machine learning)
5. Tool-calling assistant (LLM apps)
6. Document Q&A Assistant (capstone)
