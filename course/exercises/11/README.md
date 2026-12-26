# Invented text with a local model

## Concept

Harbour View Hotel's new review page needs reviews to test with: happy ones, angry ones, short and long. Real guests' reviews are personal data, so the team invents them. Faker can make up a name, and it cannot write a believable paragraph about a stay. A **language model** can: a program, trained on a great deal of text, that continues a piece of text one word at a time. Given a request such as "write a short review by a guest who stayed two nights in a suite", it writes one.

A model's text needs more checking than Faker's names, not less. A model can slip an email address or a phone number into a review, talk about itself ("As an AI, I have not stayed in a hotel"), ignore the room it was asked about, or write the same review twice. So this lesson builds the whole loop: a prompt for each invented stay, a check on every reply, another try when a reply fails, and a measure of how many reviews repeat. The model runs on your own computer, so nothing about the stays leaves it.

## Theory

**A prompt per row.** A **prompt** is the text you send to the model. Writing one prompt per invented stay, from the stay's own values (the room, the number of nights, how the guest felt), ties each review to a row, so the reviews have the spread of the table: as many suites as the table has, as many disappointed guests as you chose. `build_prompt(stay)` fills the values into one fixed sentence, which also tells the model what not to write: names, email addresses and phone numbers. A small model does not always obey, which is why the checks exist.

**A local model, through Ollama.** [Ollama](https://ollama.com/) is a free program that downloads models and runs them on your own computer. It answers on the address `http://127.0.0.1:11434`, which only your own computer can reach. The course's model is `qwen2.5:0.5b` ([its page](https://ollama.com/library/qwen2.5)): Qwen 2.5 with about 0.5 billion **parameters**, the numbers that a model learns in training. It is small for a language model, 398 MB to download, and runs on an ordinary laptop with no graphics card. Its licence, Apache 2.0, allows this use. `ask_ollama` in `main.py` sends the prompt to Ollama's [generate API](https://github.com/ollama/ollama/blob/main/docs/api.md) with three settings:

- `seed`: as in step 1.1, the starting number of the model's random choices, so that the same prompt gives the same reply on the same computer;
- `temperature`: how freely the model picks its words. At 0 it always takes the likeliest next word; this lesson uses 0.8 so that reviews differ;
- `num_predict`: the most **tokens**, pieces of words, that one reply may have; 120 is enough for a few sentences.

**Two ways to run this lesson.** Read this before you run anything:

- **The tests, and `python main.py`, use no model.** They use the course's **stand-in model**, `course_support/stand_in.py`: a function that returns hand-written replies, in order. The replies are not a recording of any model. They are written in the shape a small model's replies take, with the faults its replies really have, so that every check has something to catch. Because they are the same every time, the tests and the numbers in this lesson are the same for everyone, and nothing needs a download.
- **`python main.py --live` uses the real model** through Ollama, if you have set it up. Its replies are different from the stand-in's, and can differ between computers, so its numbers are yours to read; this lesson quotes none of them.

**Check every reply.** `check_review(text, stay)` returns the list of checks that a reply fails, and an empty list means it is kept:

- **Length:** fewer than 12 words says too little to test a review page with, and more than 80 is not the short review that was asked for. Both limits are choices, named `MIN_WORDS` and `MAX_WORDS`.
- **Contact details:** anything shaped like an email address (text, "@", text), and any run of 7 or more digits, which may have single spaces between them, as a phone number has. Even a safe address such as one at example.com is rejected: a review has no reason to carry one, and the next one may not be safe.
- **Model talk:** a reply that starts with "As an AI", "Sure", "Here is" and the like is the model talking about the task, not a guest writing a review.
- **Topic:** the review must name the room it was asked about. A review of a suite that never mentions the suite does not test what the row says.

**Retry, and know when to stop.** When a reply fails, `invent_reviews` asks again, up to 3 times (`MAX_ATTEMPTS`, a choice). Each try is a model call, which costs time, and on a paid service money, so a stay whose replies keep failing is given no review and counted, rather than tried forever. The number of calls per kept review is the real cost of the text, and a prompt that needs fewer tries is a better prompt.

**Repeats.** A model asked similar things writes similar text, and two identical reviews test a review page no better than one. `distinct_share(reviews)` measures the share of reviews that are different from each other, counting two as the same when they match after lower-casing and squeezing spaces. A share well below 1 says the text needs more variety: a higher temperature, or more varied prompts.

## Check questions

```question
id: why-check-model-text
prompt: The prompt says "Do not include any names, email addresses or phone numbers". Why does the lesson still check every reply for them?
options:
  - Because the prompt is ignored by Ollama
  - Because a model does not always follow its instructions, and only a check proves that a kept review has none
  - Because the check makes the model faster
answer: Because a model does not always follow its instructions, and only a check proves that a kept review has none
explanation: >-
  An instruction makes a fault less likely; it does not rule it out, and a small model breaks instructions more often
  than a large one. In the stand-in replies, one review carries an email address and another a phone number, and the
  checks reject both.
```

```question
id: stand-in-or-live
prompt: Which of these uses the real model?
options:
  - Run tests in the workshop
  - python main.py
  - python main.py --live, with Ollama running and the model downloaded
answer: python main.py --live, with Ollama running and the model downloaded
explanation: >-
  The tests and the plain run use the stand-in model's hand-written replies, so they need no model and give the same
  result for everyone. Only --live asks Ollama, and its replies are your own.
```

```question
id: cost-of-retries
prompt: With the stand-in replies, 7 of 8 stays get a review from 15 model calls. What does that tell you?
options:
  - The model is broken
  - More than half the calls are wasted on replies that fail a check, so the real cost per kept review is about 2 calls; a better prompt would lower it
  - Every review is safe to publish
answer: More than half the calls are wasted on replies that fail a check, so the real cost per kept review is about 2 calls; a better prompt would lower it
explanation: >-
  Fifteen calls for seven reviews is 15 / 7, about 2.1 calls per review, so 8 of the 15 calls were rejected. With a
  model on your own computer the cost is time; with a paid service it is money too.
```

```question
id: distinct-why
prompt: In your own words, why measure the share of reviews that are different from each other?
answer: Because a model asked similar questions writes similar text, and repeated reviews add nothing to a test. The share shows whether the invented text has the variety of real reviews, and when to raise the temperature or vary the prompts.
explanation: >-
  Each review can pass every check while the set as a whole is poor. That is the same lesson as the average stay in
  step 1.1: rows can each be fine while the table is not. Step 1.3 measures the table as a whole.
```

## Hands-on

`main.py` gives you `ask_ollama`, the eight invented stays in `STAYS` and the settings, each named and explained. Write four functions, and read `test_main.py` first, because the tests are the specification:

- `build_prompt(stay)`: the fixed sentence in the docstring, with the stay's values filled in, and "1 night" for a one-night stay.
- `check_review(text, stay)`: the checks above, with the messages and order in the docstring. `re.search(r"\S+@\S+", text)` finds an email address, and `re.search(r"\d(?: ?\d){6,}", text)` finds 7 or more digits with at most single spaces between them. `text.lower().startswith(MODEL_TALK)` accepts a tuple, and is true when the text starts with any of its entries.
- `invent_reviews(stays, generate)`: the retry loop. `generate` is any function from a prompt to a reply: the stand-in in the tests, Ollama with `--live`.
- `distinct_share(reviews)`: the share of different reviews, from 0 to 1.

Press **Run tests**, and use **Compare** when you are stuck.

**Then run it with the stand-in.** In a second terminal, from the `course` folder:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/11
python main.py
```

The first line says the replies come from the stand-in model. The deluxe stay's first reply is rejected because it has an email address; the suite's first two are rejected because one talks about itself and one is too short. The disappointed guest in a standard room gets no review: all 3 replies fail, two of them starting "As an AI". In all, 7 of 8 stays have a review, from 15 model calls, which is 2.1 model calls per kept review, and 86% of the kept reviews are different from each other, because the last review repeats the first word for word.

**Then try the real model (optional).** In the `course` folder, run `npm run local-model`. It checks that Ollama is installed and running, starts it if it is not running, and downloads `qwen2.5:0.5b` (398 MB, once). If Ollama is not installed, it shows how to install it and changes nothing. Then, in the playground folder, run `python main.py --live`. The first line names the model. If Ollama is not answering, it says so and names the command to run. Compare its numbers with the stand-in's: how many calls per kept review, and which checks fail most. **Experiment:** set `TEMPERATURE` to 0 and run `--live` again. Similar prompts now get more similar replies, and the share of different reviews is likely to fall.

## Recap and next

You invented text from table rows with a local model, checked every reply before keeping it, retried the failures within a limit, and measured how many reviews repeat. The stand-in model made it repeatable and testable with no model at all. **Next:** step 1.3 asks whether an invented table as a whole looks like the real one, and measures it.
