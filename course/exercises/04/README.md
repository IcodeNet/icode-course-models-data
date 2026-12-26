# Recap: what we learned

Module 0 started from what Harbour View Hotel needs and sorted each need by the half of the course that answers it: invented data that describes nobody real, or a model that the hotel runs and serves itself. Writing down which kind of answer a need has comes before choosing any tool.

There is no hands-on in this step. `notes.md` is yours to fill in.

## What each step solved

| Step | The problem | What you built | What changes in production |
|---|---|---|---|
| 0.1 Start here | Not every need is for the same kind of answer | A check of which half of the course answers each need | Start every project by writing down whether it needs data, a model you control, or a model for many users |

## Check questions

```question
id: which-half
prompt: The hotel's developers need realistic reviews to test a search box, and may not use real guests' reviews. Which half of the course answers that?
options:
  - Invented data, because the need is for text that describes nobody real
  - Self-hosting, because the need is for a model on the hotel's own computer
  - Serving, because the need is for many users at once
answer: Invented data, because the need is for text that describes nobody real
explanation: >-
  The need is for data, not for a model that answers users. Step 0.1 sorts each need this way before any tool is
  chosen.
```

```question
id: seed-again
prompt: Two developers run the same generator and get different rows. What is most likely missing?
options:
  - A fixed seed
  - A larger table
  - A network connection
answer: A fixed seed
explanation: >-
  The seed is the starting number of the random-number generator. With the same seed, everyone and every test gets
  the same invented rows, so a result can be checked again.
```

```question
id: safe-and-realistic-again
prompt: In your own words, what goes wrong with invented data that is safe but not realistic?
answer: It protects real people, but a test on it tells you little, because the product meets data with a different shape in real use, and tests that pass on the invented data can fail on real data.
explanation: >-
  Invented data has to keep both promises. Module 1 builds safety into the details and checks realism with numbers.
```

## Further reading

- [Faker's documentation](https://faker.readthedocs.io/en/stable/): every kind of detail it makes up, its locales, and how to seed it.
- [numpy's random generator](https://numpy.org/doc/stable/reference/random/generator.html): seeds, and the distributions that the course's generators draw from.

**Next:** step 1.1 invents a table of 1,000 guests that keeps the hotel's rules.
