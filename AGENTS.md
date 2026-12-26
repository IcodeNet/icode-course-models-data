# AGENTS.md: repository rules for AI coding agents

## Mission
Build **Hosting models and synthetic data** as an Icode Workshop course in `course/`, for people who can read simple Python and need two things that AI products depend on: data to build and test with that describes nobody real, and models that run on hardware they control. A learner invents tabular data with Faker and their own generators; invents text with a small local model; checks that the invented data has the shape of the real thing; proves that no real person leaks in; serves a model locally; shrinks it for a small device; serves many users at once; and writes a costed plan for the cloud. Every step connects a concept, check questions, working code and automated tests, and every claim in a lesson is backed by a source or a test.

## The course plan
- **Problem:** teams test AI products on copies of real customer data, which they may not share, and they send every request to a paid model in someone else's cloud, without knowing what running their own would cost or need.
- **Goal:** invent tabular data and text that are realistic and safe to share, and prove both; run a model on your own computer, make it small enough for a small device, serve it to many users, and cost a cloud plan.
- **Main terms:** synthetic (invented) data, seed, reference data, distribution, correlation, re-identification, self-hosting, inference, quantisation, throughput and latency.
- **Before:** simple Python. The course on prompt engineering with local models helps and is not required.
- **Lessons:** Start here (needs, and the half of the course that answers each) → 1 invented tabular data (Faker and own generators) → 2 invented text with a local model → 3 is it realistic? compare to the shape of real data → 4 proving no real person leaks in → 5 serve a model locally (Ollama, llama.cpp) → 6 shrink it for a small device (quantisation, ONNX Runtime) → 7 serving many users: batching, limits, load test → 8 a costed cloud plan, live step optional.
- **Modules:** Module 1 · Inventing data (steps 1.1–1.3, recap step 1.4, folders `10`–`13`); Module 2 · Safe data, local models (the leak check, serving a model locally, shrinking it, then a recap; folders from `20`); Module 3 · Serving at scale (serving many users, a costed cloud plan, then a recap; folders from `30`). This split is a plan, to confirm when the lesson on the leak check is written.
- **Ends with:** a costed plan for serving a model to many users, backed by a load test on your own computer.
- **Next:** [AI governance](https://github.com/IcodeNet/icode-course-ai-governance), which tests models for unfair results and keeps the records that the rules ask for.

## Source of truth
- This file holds durable repository rules, not chat history.
- `README.md` states what the course is and how to run it; `course/course.json` defines its modules and step order; each lesson (`course/exercises/<NN>/README.md`) defines a step's scope.
- `docs/learner-review-rubric.md` is the review the course passes before it is listed. [`docs/authoring.md`](docs/authoring.md) holds the step-numbering rule; the full authoring guide is in [icode-course-template](https://github.com/IcodeNet/icode-course-template).
- Do not invent decisions. When instructions conflict, ask rather than silently changing scope.

## Rules that never change
1. **Python first.** The one track is `python`. Lessons, starters, tests and solutions are Python. Other languages are a later, separate decision.
2. **Invented data only.** Every dataset is generated in code with a fixed seed (`course_support.reference` and the lessons' own generators). No real hotel, person, customer, employer or organisation appears in any row, email, review, example or name. Harbour View Hotel is invented.
3. **Offline and free.** No lesson needs a network, an API key or a paid service. A lesson that uses a model uses a small, free one through Ollama on the learner's own computer, pinned in `course/package.json` (`config.localModel`), and its tests pass without it, on recorded or hand-written replies that the lesson names as such. The planned cloud-plan lesson's live step is optional, and its tests need no cloud account. CI has no network beyond setup and downloads no model. Keep CI small: it runs on every pull request.
4. **British English** in every learner-facing word: colour, behaviour, organisation, catalogue, licence (noun), artefact. Code identifiers keep the libraries' own spelling.
5. **Present tense only.** Lessons, READMEs, docs, code comments, test names and UI text describe what exists now and why, as if written fresh today. Never mention history: no "was step NN", "formerly", "renamed", "replaces", "moved from", "previously", "now does X instead of Y", and no references to old commits. Name planned work only as a plan ("A later module covers serving at scale"). History belongs in commit messages and PR descriptions.
6. **Explain every term** the first time a lesson uses it, in plain English: seed, distribution, correlation, p-value, quantisation, latency and the rest. Keep the technical term; add the explanation beside it.
7. **Public repository, learner-facing content.** Course files carry no internal project names, ticket numbers, tooling names or planning references. A learner can read every word.
8. **Measure, never eyeball.** Invented data is judged by checks with numbers (rules kept, shapes compared, leaks searched for), and a served model by measured numbers (latency, throughput, memory, cost), never by how its output looks.
9. **No unexplained numbers.** Every threshold, seed, share or tolerance is a named constant with a comment saying what it means and whether it is a choice. Every number quoted in a lesson comes from running its `main.py`.

## Course structure
- `course/` is a standalone npm project that runs the Python course. The engine is pinned by commit in `course/icode/engine.json`; change the pin only in its own reviewed PR, after `npm test` passes on the new commit.
- The Python code of the course lives at the repository root: `pyproject.toml` pins the direct dependencies exactly, `requirements.lock` pins everything (regenerate it with `uv pip compile pyproject.toml --universal --python-version 3.12 -o requirements.lock`), and `src/course_support/` is the package the lessons import (the invented reference data). `tests/` holds the repository's own tests.
- Modules are listed in `course/course.json`. Module 0 is the introduction (step 0.1, folder `00`): it states the goal, defines the main terms and places the course on the learning path. Folder IDs: a block per module, ascending, recap last; never reuse an ID a published course has used, so gaps are fine. Each module owns the block `M0`–`M9`, where M is its number (Module 1 owns `10`–`19`, Module 2 owns `20`–`29`), and every module ends with exactly one recap step. Learners see module and step numbers (`0.1`, `1.2`), never folder IDs, so lessons and docs write a step as step 1.2. Once a course is published, keep its step IDs. Step IDs rise in order within a module; only the recap may sit out of order. Never reuse an ID a published course has used. To add a step later, pick an unused ID that keeps the order. Numbering steps with spare IDs between them (for example `10`, `12`, `14`) leaves room. See [`docs/authoring.md`](docs/authoring.md).
- Each step folder holds `lab.json` (`"runtime": "python"`, `"entry": "main.py"`), `README.md`, `problem/` (failing starter and tests) and `solution/` (passing). The test files are identical in both. Step logic stays inside its step. A step's tests are named `test_*.py`.
- Dependencies are exact versions in `pyproject.toml`. Check the versions on PyPI before each lesson that needs a new package, and update `requirements.lock` in the same PR.

## Lab lifecycle
Every hands-on step is written in this order:
1. **Lesson:** Concept, then Theory, written for someone meeting the idea for the first time.
2. **Check questions:** 3–5 questions in the format of the engine's `docs/check-questions.md`, each with an explanation of why the answer is right.
3. **Failing starter:** `problem/` with each function raising `NotImplementedError("Not implemented: <name>")`.
4. **Tests:** the specification, identical in `problem/` and `solution/`, on invented data.
5. **Solution:** `solution/` passes every test.
6. **Recap:** the module's recap step (`"isRecap": true`): what each step solved, what changes in production, check questions and Further reading.

## Data, cost and secrets
- Lessons use numpy, Faker and scipy on the CPU, with small invented datasets (a few thousand rows at most) so that a test runs in seconds on a laptop.
- No lesson's tests use a paid provider, a cloud account, the network or a model download. A local model is optional for the learner and never needed by CI.
- Never commit credentials, API keys, tokens, connection strings or private data. Commit `.env.example` placeholders only.
- Use synthetic data only in examples, fixtures and tests. No real hotels, people, customers, employers, email addresses or phone numbers.
- All lesson text, examples and code are original. Never copy another course.

## Evidence-first delivery
- No statement without evidence. Never claim something is implemented, tested, reviewed, merged or complete without a verifiable artefact: a commit SHA, a CI run, test output or a PR.
- Distinguish planned, implemented, committed locally, pushed, CI verified and complete. A local commit is not a push; a green check proves only what it ran.
- Report the commands you ran and their results, what is untested, and any limitations.
- Check every API name against the installed version before it goes into a lesson (`python -c "import faker; ..."`, or the package source), and link the official documentation for it.

## Pull requests and review
- Small PRs: one lesson, one fix or one tooling change each, with CI green (`verify`, `course`, link health).
- **Independent review:** the author never reviews their own PR. An agent cannot self-certify its work; a review names who or what ran it and records its output.
- Every review includes a human-reader check of learner-facing text: no unexplained ids, numbers or codes; technical terms kept and explained in simple English.
- Every change updates the documentation it affects (README lesson table, `docs/`).
- Before a course is listed, it passes the learner review in `docs/learner-review-rubric.md`, with every finding fixed or recorded as a decision.

## Definition of done
A step is done when its lesson, check questions, starter, tests, solution and recap entry exist; `npm run validate` and `npm test` pass in `course/`; `python -m pytest`, `ruff check .` and `ruff format --check .` pass at the root; its links pass the link check; and any cost is documented.
