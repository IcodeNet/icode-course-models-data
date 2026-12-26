# Start here: the goal, the ideas and the path

## Concept

An AI product needs data long before it has customers: rows to fill a booking screen, reviews to test a review page, questions to check a chatbot's answers. The quick way is to copy real customers' data into the test system, and that puts real people at risk: test systems are shared, copied and less well guarded. The product also needs a model, and the quick way there is to send every request to a paid model in someone else's cloud, which costs money on every request and sends your data away.

This course teaches the other way on both counts. You **invent** the data, so that it describes nobody real, and you check with numbers that it still looks like the real thing. And you **host** the model yourself, on your own computer, on a small device or on a server that you rent, and you measure what that takes and costs.

**The goal.** By the end of this course, you can invent tables and text that describe nobody real; check that they have the shape of the real thing and that no real person has leaked in; run a model on your own computer; make it small enough for a small device; serve it to many users at once; and write a costed plan for running it in the cloud.

**How it runs.** The examples follow an invented hotel, called Harbour View Hotel, its guests, their stays and their reviews. Every row is made up by a program with a fixed seed, and no row describes a real hotel or person. The written lessons run on your own computer, offline and at no cost, with [numpy](https://numpy.org/doc/stable/), a free Python library for arrays of numbers, [Faker](https://faker.readthedocs.io/en/stable/), a free Python library that makes up names, addresses and other details, and [SciPy](https://docs.scipy.org/doc/scipy/), a free Python library for statistics. Step 1.2 can also use a small free model on your own computer; its tests pass without one.

```text
Module 0      start here: needs, and the half of the course that answers each one
Module 1      inventing data: tables, text, and a check that it looks real
Planned       proving that no real person leaks in
Planned       a model on your own computer, and a smaller one for a small device
Planned       serving many users, and a costed plan for the cloud
```

Modules 0 and 1 are written. The later lessons are planned, and their modules are numbered when they are written.

**What you need to know first:** simple Python (functions, lists, dictionaries and loops). You need no statistics beyond an average: each lesson explains the ideas it uses.

**New to Icode Workshop?** Watch how it works before you go on: the [short video](https://cdn.jsdelivr.net/gh/IcodeNet/Icode-workshop@bd0797be1fec09676fd2e42664b6fc4026d1062d/docs/video/workshop-how-it-works-90s.mp4) (1 minute 24 seconds) or the [full tour](https://cdn.jsdelivr.net/gh/IcodeNet/Icode-workshop@bd0797be1fec09676fd2e42664b6fc4026d1062d/docs/video/workshop-how-it-works-3min.mp4) (3 minutes 20 seconds). Both show how to read a lesson, run the tests, reset your code and compare it with the solution. They are filmed in another iCode course, so the lessons look different and the buttons are the same. The voice is AI-generated, and [captions](https://github.com/IcodeNet/Icode-workshop/tree/main/docs/video) are available.

## Theory

**Synthetic data** is data that a program makes up instead of collecting it from real people. This course calls it **invented data**, which says the same thing in plain words. It is useful only when it is two things at once: **safe**, so that no row describes or points to a real person, and **realistic**, so that a test on it tells you how the product will behave on real data.

**The main terms.** These come up in every lesson.

| Term | What it means | For Harbour View Hotel |
|---|---|---|
| Seed | The starting number of a random-number generator: the same seed gives the same "random" rows every time | Everyone who runs step 1.1 gets the same 1,000 guests |
| Reference data | The data that the invented data must resemble: in a real project, the real table that you may study and may not copy | The hotel's table of past stays |
| Distribution | How the values of one column are spread: which are common, which are rare | Most stays are short, a few are long |
| Correlation | How two columns move together: when one is high, is the other high too? | Bigger groups book further ahead |
| Re-identification | Working out who a row describes, from details that look harmless on their own | A rare room, date and age that fit one real guest |
| Self-hosting | Running a model on a machine that you control, instead of calling someone else's service | A model on the front-desk computer |
| Inference | Using a trained model to answer: each question it answers is one inference | Writing a reply to a guest's message |
| Quantisation | Storing a model's numbers with fewer digits, so that it needs less memory and runs faster, at some cost in quality | Fitting a model on a small tablet |

**Two kinds of check.** Invented data is judged by checks that give a number or a yes and no: does every row keep the hotel's rules, are the columns spread as in the reference, does any row match a real person? A served model is judged by measured numbers too: how long an answer takes (**latency**), how many answers a second it gives (**throughput**), how much memory it needs and what it costs. Neither is judged by how it looks.

**Where this course fits.** An AI engineer builds products on top of models, and has to test them without real people's data and run them at a cost the business can carry. This course sits on the path to becoming an AI engineer:

| Step on the path | What it adds |
|---|---|
| [Prompt engineering with local models](https://github.com/IcodeNet/icode-course-prompt-engineering) | Asking a language model well, and measuring the answers |
| [LangChain and LangGraph](https://github.com/IcodeNet/langchain-langgraph-course) | Agents: models that use tools, remember and act |
| [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals) | Testing an agent with golden sets (cases with trusted answers), judges and traces |
| [Classic ML and text analysis](https://github.com/IcodeNet/icode-course-ml-text) | Small models for numbers, labels, groups and text |
| **This course** | Invented data that is safe to share, and models that you host yourself |
| [AI governance: fairness, explainability and compliance](https://github.com/IcodeNet/icode-course-ai-governance) | Testing models for unfair results, and keeping the records that the rules ask for |

None of them is required first. The golden sets of the evals course and the fairness tests of the governance course both need data, and when real data may not be used, invented data from this course fills the gap.

## Check questions

```question
id: which-kind-test-data
prompt: Harbour View Hotel needs a thousand guest records to test its new booking screen. Which half of the course answers that?
options:
  - Synthetic data, because the need is for rows that describe nobody real
  - Self-hosting, because the booking screen runs on the hotel's computers
  - Serving, because many guests will use the screen
answer: Synthetic data, because the need is for rows that describe nobody real
explanation: >-
  The need is for data to test with, and real guests' data may not be copied into a test system. Invented rows
  answer it. Step 1.1 builds exactly this table.
```

```question
id: which-kind-tablet
prompt: The front-desk tablet has little memory and no network. Which idea from the table lets a model run on it?
options:
  - A seed
  - Quantisation
  - Correlation
answer: Quantisation
explanation: >-
  Quantisation stores a model's numbers with fewer digits, so that it needs less memory and runs faster, at some
  cost in quality. With no network, the model has to run on the tablet itself, which is self-hosting. The planned lesson on
  shrinking a model measures what quantisation saves and what it costs.
```

```question
id: why-a-seed
prompt: Why does every generator in the course start from a fixed seed?
options:
  - To make the data more random
  - So that everyone, and every test, gets the same invented rows, and a result can be checked again
  - Because Faker cannot run without one
answer: So that everyone, and every test, gets the same invented rows, and a result can be checked again
explanation: >-
  A random-number generator that starts from the same seed gives the same numbers every time. That makes the
  invented data repeatable: a test that passes today passes tomorrow, and a number in a lesson is the number you see.
```

```question
id: safe-and-realistic
prompt: In your own words, why must invented data be both safe and realistic?
answer: Safe, so that no row describes or points to a real person, which is the reason for inventing it. Realistic, so that a test on it tells you how the product behaves on real data; data that is safe and unrealistic passes tests that real data would fail.
explanation: >-
  Each one alone is easy: random noise is safe and useless, and a copy of the real table is realistic and unsafe.
  Steps 1.1 to 1.3 build realism and check it with numbers; the planned leak check checks safety.
```

## Hands-on

Your first job is to match needs to the half of the course that answers them. `main.py` holds `KINDS`, which names each kind of answer by what a need asks for, and `NEEDS`, which lists five needs that the hotel has, each with what it asks for. Write two functions, and read `test_main.py` first, because the tests are the specification:

- `kind_for(asks_for)` returns the kind of answer for a need that asks for `asks_for`: `kind_for("data that describes nobody real")` is `"synthetic data"`. Anything that is not in `KINDS` raises a `ValueError`.
- `plan(needs)` groups the needs by kind, in the order given, with every kind present even when no need asks for it.

Press **Run tests**. A starter fails with "Not implemented" until you write the function, so red at the start is normal. **Compare** shows your code beside the solution when you are stuck.

**Then run it.** Leave the terminal that runs `npm start` open. Open a second one, go to the `course` folder in it, and run:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/00
python main.py
```

On Windows, activate with `.venv\Scripts\activate`. Two needs are synthetic data, two are self-hosting and one is serving. **Experiment:** add the need `"Sample guest emails to test the inbox filter"` to `NEEDS`, asking for `"data that describes nobody real"`, and run it again. It is synthetic data, as text this time, and step 1.2 builds it.

## Recap and next

You know the goal of the course, the main terms and where it sits on the path, and you can tell which half of the course answers a need. **Next:** the Module 0 recap, then step 1.1, which invents a table of 1,000 guests that keeps the hotel's rules and is safe to share.
