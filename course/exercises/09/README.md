# Recap: what we learned

Module 1 started from a hotel that needs data to test with and may not copy its guests' data, and invented three things: a table of guests, reviews of their stays, and a table of stays with the shape of the real one. One idea sits under all three lessons. Invented data is worth only what its checks prove: every row against the rules, every reply from a model before it is kept, and the table as a whole against the reference. The thresholds of those checks (the word limits, the number of tries, the p-value and the correlation gap) are decisions that a person makes and writes down.

## What each step solved

| Lesson | The problem | What you built | What changes in production |
|---|---|---|---|
| Start here | Not every need is for the same kind of answer | A check of which half of the course answers each need | Start every project by writing down whether it needs data, a model you control, or a model for many users |
| 1. Invented tabular data | Real guests' details may not be copied into a test system | A seeded generator with Faker names and never-real contact details, and a rule check on every row | Take the rules from the real table and the people who run it, and run the check in CI on every change to the generator |
| 2. Invented text with a local model | A model writes believable text and breaks its instructions | A prompt per row, a check on every reply, a retry limit and a repeat measure | Record the model, its tag and its settings with the data, and keep real replies to test the checks with |
| 3. Is it realistic? | Valid rows can make an unrealistic table | A report of distributions and correlations against the reference | Compare with the real table where it is kept, and keep only the summaries, never the rows |

## Check questions

```question
id: two-promises
prompt: Which two things must invented data be, and which lessons check each?
options:
  - Fast and small; lessons 1 and 2
  - Safe, so that no row points to a real person, and realistic, so that a test on it means something; lessons 1 and 2 build safety into the details, lesson 3 checks realism, and lesson 4 checks safety
  - Random and large; lesson 3
answer: Safe, so that no row points to a real person, and realistic, so that a test on it means something; lessons 1 and 2 build safety into the details, lesson 3 checks realism, and lesson 4 checks safety
explanation: >-
  Random noise is safe and useless, and a copy of the real table is realistic and unsafe. Each lesson of Module 1
  adds a check for one of the two, and lesson 4 adds the check that no real person leaks in.
```

```question
id: which-check
prompt: An invented table of 1,000 stays keeps every rule, and its average stay is 7.6 nights against the reference's 3.0. Which check catches it?
options:
  - The rule check of lesson 1
  - The distribution check of lesson 3, with the Kolmogorov-Smirnov distance and p-value
  - The repeat measure of lesson 2
answer: The distribution check of lesson 3, with the Kolmogorov-Smirnov distance and p-value
explanation: >-
  Every row is valid, so the rule check passes. The column's spread is wrong, and lesson 3's check fails it with a
  distance of 0.573 and a p-value of 0.0.
```

```question
id: decisions-in-code
prompt: In your own words, which choices in Module 1 were made by people rather than worked out by a program, and why are they named constants in the code?
answer: The seeds, the number of rows, the word limits of a review, the number of tries, the model's temperature, the p-value threshold and the largest allowed correlation gap. They change the result, so they are named and commented in one place where a reviewer can find, question and change them.
explanation: >-
  A generator and a test compute; the thresholds around them are decisions. Lesson 3's experiment showed one: a
  stricter p-value threshold fails a column that matches.
```

## Further reading

- [Faker's documentation](https://faker.readthedocs.io/en/stable/): every kind of detail it makes up, its locales, and how to seed it.
- [numpy's random generator](https://numpy.org/doc/stable/reference/random/generator.html): the distributions that the course's generators draw from.
- [scipy's statistical functions](https://docs.scipy.org/doc/scipy/reference/stats.html): the Kolmogorov-Smirnov test and many others for comparing samples.
- [Ollama's API](https://github.com/ollama/ollama/blob/main/docs/api.md): every setting a local model takes, which lesson 5 uses to serve one.
