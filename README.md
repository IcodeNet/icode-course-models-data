# Hosting models and synthetic data

AI products need two things that are easy to get wrong. They need data to build and test with, and copying real customers' data into a test system puts real people at risk. And they need models, which most teams rent from someone else's cloud, one paid request at a time, without knowing what running their own would cost or need. This course teaches you to invent data that is realistic and safe to share, prove both, and run models on hardware you control.

**The goal:** invent tables and text that describe nobody real; check, with numbers, that they have the shape of the real thing and that no real person has leaked in; run a model on your own computer; make it small enough for a small device; serve it to many users at once; and write a costed plan for running it in the cloud.

**Who it is for:** developers who can read simple Python and want to build and test AI products without real customer data or a paid model. You need no statistics beyond an average.

**Free and offline.** There is no account, no API key and no charge. The written lessons use [numpy](https://numpy.org/doc/stable/), [Faker](https://faker.readthedocs.io/en/stable/) and [scipy](https://docs.scipy.org/doc/scipy/), free Python libraries, on data that the course generates in code. Every guest, stay and review is invented, so no row describes a real hotel or person. Step 1.2 can use a small free model, `qwen2.5:0.5b` (398 MB), on your own computer through [Ollama](https://ollama.com/). It is optional: the lesson's tests use hand-written stand-in replies and need no model.

Every lesson connects a concept, the theory with links to official sources, check questions with explained answers, and a coding task with tests, in [Icode Workshop](https://github.com/IcodeNet/Icode-workshop), the course engine.

## The lessons

The examples follow an invented hotel, called Harbour View Hotel, its guests, their stays and their reviews.

| # | Lesson | The idea | You build | Status |
|---|---|---|---|---|
| 0.1 | Start here | The goal, the main terms and the path | A check of which half of the course answers each need | Written |
| 1.1 | Invented tabular data | Seeds, Faker, and your own generators for what must never be real | A table of 1,000 invented guests that keeps the hotel's rules | Written |
| 1.2 | Invented text with a local model | A prompt per row, checks on every reply, and retries | Invented reviews, each checked before it is kept | Written |
| 1.3 | Is it realistic? | Distributions, correlations and a simple statistical test | A report that compares invented data with a reference | Written |
| – | Proving no real person leaks in | Copies, near copies and rare combinations | A leak check that an invented table must pass | Coming next |
| – | Serve a model locally | Ollama and llama.cpp, and what a model server does | A model answering on your own computer, measured | Coming next |
| – | Shrink it for a small device | Quantisation and ONNX Runtime | A smaller model, with its speed and quality measured | Coming next |
| – | Serving many users | Batching, limits and a load test | A load test that finds where the server slows down | Coming next |
| – | A costed cloud plan | What hosting a model costs, and a live step that is optional | A plan with its costs worked out | Coming next |

The # column is the step number that the workshop shows: the module, a dot, and the step's place in the module. Planned lessons get theirs when they are written. Each module ends with a recap step: [Module 0's](course/exercises/04/README.md) is step 0.2 and [Module 1's](course/exercises/13/README.md) is step 1.4. Each goes back over what each step solved and what changes in production, and has no hands-on.

## Where this course fits

It sits on the path to becoming an AI engineer, beside the courses on language models:

1. [Prompt engineering with local models](https://github.com/IcodeNet/icode-course-prompt-engineering): ask a model well, and measure the answers.
2. [LangChain and LangGraph](https://github.com/IcodeNet/langchain-langgraph-course): build agents that use tools.
3. [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals): test an agent with golden sets (cases with trusted answers), judges and traces.
4. [Classic ML and text analysis](https://github.com/IcodeNet/icode-course-ml-text): small models for numbers, labels, groups and text.
5. **This course:** invented data that is safe to share, and models that you host yourself.
6. [AI governance: fairness, explainability and compliance](https://github.com/IcodeNet/icode-course-ai-governance): test models for unfair results, and keep the records that the rules ask for.

None of them is required first. Invented data is what the evals course's golden sets and the governance course's tests are made of, when real data may not be used.

## What you need

- **Python 3.12 or later**, from [python.org](https://www.python.org/downloads/).
- **Node.js 22.13 or later**, with npm. You write Python; Node.js runs Icode Workshop.
- **Git.**
- **Optional: [Ollama](https://ollama.com/download)**, to try step 1.2 with a real model. `npm run local-model` checks it, starts it and downloads the course's model; it shows how to install Ollama if it is missing, and installs nothing itself. The tests never need it.

## Start

```sh
git clone https://github.com/IcodeNet/icode-course-models-data.git
cd icode-course-models-data/course
npm run help     # shows the set-up step by step; it only looks, so run it whenever you are unsure
npm run setup    # installs the course engine and a private Python environment in course/.venv
npm run doctor   # checks the engine, Node.js, Python and the pinned packages
npm start        # opens the workshop at http://127.0.0.1:5173
```

Run every `npm` command in the `course` folder. `npm run setup` installs the exact package versions from [`requirements.lock`](requirements.lock) into a virtual environment, a private folder of Python packages, so nothing is installed system-wide. If another program already uses one of the workshop's ports, `npm start` uses the next free port and prints the address to open.

Pick a lesson, edit **Your code**, then choose **Run tests**. Your work is saved in `course/.workshop/`, which git ignores. **Reset your code to the starter** brings the starter back and keeps a backup.

Each lesson ends with a program to run yourself:

```sh
cd course
source .venv/bin/activate                          # Windows: .venv\Scripts\activate
cd .workshop/tracks/python/playgrounds/10          # the step's folder: 10 for step 1.1
python main.py
```

### Run it in the cloud (GitHub Codespaces)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/IcodeNet/icode-course-models-data)

The dev container comes with Node.js 22, Python 3.12 and Git. When the codespace is created it runs `cd course && npm run setup`; each time a client attaches, the workshop starts and opens in a browser tab (port 5173). Keep the forwarded ports private, the default. A codespace runs under your own GitHub account and uses its monthly allowance ([how Codespaces use is measured](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)). Stop it when you take a break. Your progress in `course/.workshop/` lives in the codespace, not in git, so pushing does not save it, and deleting the codespace deletes your progress. Before you delete it, download that folder or copy the files you want to keep.

## Course commands

From `course/`:

| Command | What it does |
|---|---|
| `npm run help` | A set-up tutorial in the terminal: shows what is done, explains each step and gives the next command. It changes nothing |
| `npm run setup` | Installs the engine and the Python environment |
| `npm run doctor` | Checks the engine, Node.js, Python and the packages, and whether Ollama has the course's model (a warning only) |
| `npm run local-model` | Optional: gets Ollama and the course's model, `qwen2.5:0.5b`, ready for step 1.2's `--live` run |
| `npm start` | Starts the workshop |
| `npm run validate` | Checks the course structure and the check questions |
| `npm test` | Checks that every starter fails and every solution passes |
| `npm run test:tools` | Unit tests for the course's runner scripts |
| `npm run certificate -- --name "Your name"` | Issues a certificate once every coding task passes |

From the repository root, with the course's environment active:

| Command | What it does |
|---|---|
| `python -m pytest` | Tests the invented reference data in `src/course_support/` |
| `ruff check .` and `ruff format --check .` | Lint (finds likely mistakes) and checks the code layout |

## Continuous integration

[`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs on every push and pull request: the link checker's unit tests and a JSON check of the manifests (`verify`), then set-up, lint, the reference data tests, the runner scripts' tests, `validate` and the engine acceptance (`course`). [`.github/workflows/links.yml`](.github/workflows/links.yml) checks external links in changed Markdown files on pull requests, and every link once a week.

## Reporting a problem

In the workshop, the flag in each step header (**Report a problem with this step**) opens a new issue with the step and versions filled in. You can also open one from [Issues](https://github.com/IcodeNet/icode-course-models-data/issues/new/choose). Never include keys, tokens or personal data.

## Licence

[MIT](LICENSE), copyright iCode.net Limited.
