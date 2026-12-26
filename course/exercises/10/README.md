# Invented tabular data

## Concept

Harbour View Hotel is building a new booking screen, and the developers want a thousand guests to test it with. The hotel has thousands of real guests, and their names, emails and phone numbers must not be copied into a test system: test systems are shared, copied to laptops and less well guarded than the real one. So the team invents the guests instead.

Inventing a table well takes three things. The rows must be **repeatable**, so that every developer and every test gets the same guests. They must keep the **rules** of the real table, so that the screen meets the same kinds of row it will meet in use: no suite booked for nine guests, no stay of minus two nights. And every detail that could reach a person, such as an email address or a phone number, must be **unable to belong to anyone real**. This lesson builds a generator that does all three, and checks every row.

## Theory

**A seed makes "random" repeatable.** A computer's random numbers come from a **random-number generator**: a formula that turns one number into the next, so that the sequence looks random. The **seed** is the number it starts from. The same seed gives the same sequence on every computer, so a generator that starts from a fixed seed invents the same table every time. In numpy, `rng = np.random.default_rng(seed)` makes a generator; `rng.integers(1, 5)` gives a whole number from 1 up to, but not including, 5; and `rng.choice(options, p=shares)` picks one of `options`, each with its share of the time. See numpy's [random generator](https://numpy.org/doc/stable/reference/random/generator.html).

**Faker makes up details that look real.** [Faker](https://faker.readthedocs.io/en/stable/) is a Python library that makes up names, addresses, dates and much more. `Faker("en_GB")` makes British details: `en_GB` is a **locale**, a language and country setting. `fake.first_name()` and `fake.last_name()` give a made-up first name and surname. Faker has its own random-number generator, so it needs its own seed: `fake.seed_instance(seed)` (see [seeding the generator](https://faker.readthedocs.io/en/stable/index.html#seeding-the-generator)). The same Faker version with the same seed gives the same names; another version can give others, which is why the course pins Faker's version exactly.

**A name alone points to nobody.** Faker combines common first names and surnames, so a name such as "Hannah Horton" may well be a real person's name somewhere. On its own that identifies nobody, because many people share it. What turns a row into a record about one real person is a name together with details that reach them: an email address that works, a phone number that rings. So those details are where the generator must be strict.

**Faker cannot be trusted with everything.** Faker's `free_email()` makes addresses at real free email services, such as gmail.com. A made-up address at a real service can belong to a real person, who would then receive your test system's emails. Do not assume: check what a library gives you. This lesson's `main.py` counts how many of 1,000 `free_email()` addresses are at real services, and all 1,000 are.

**Your own generators for what must never be real.** Two kinds of contact detail are reserved so that they can never reach anyone:

- **Email.** The internet's rules keep example.com, example.org and example.net for examples, so no real mailbox can exist at them ([RFC 2606](https://datatracker.ietf.org/doc/html/rfc2606#section-3), section 3). This lesson builds every address at example.com, from the guest's name and number, so that each one is different.
- **Phone.** Ofcom, the UK's communications regulator, keeps a set of numbers for films, books and examples, and never gives them to a real phone ([telephone numbers for drama](https://www.ofcom.org.uk/phones-and-broadband/phone-numbers/numbers-for-drama)). Among them are the 1,000 mobile numbers from 07700 900000 to 07700 900999. This lesson draws every number from that range.

**Rules from the reference.** `course_support/reference.py` holds the facts about the hotel that the invented table must keep: the three room types and their shares (60% standard, 30% deluxe, 10% suite), the most guests each room holds (2, 3 and 4), and the longest stay (14 nights). In a real project these rules come from studying the real table and asking the people who run the hotel. `problems(row)` checks every row against them and names each rule it breaks. A generator that is correct by design still gets checked, because the check is what proves it, and it catches the day someone changes the generator.

## Check questions

```question
id: seed-repeat
prompt: Two developers run the same generator with the same seed and the same Faker version. What do they get?
options:
  - Different guests, because the generator is random
  - The same guests, row for row
  - The same number of guests with different names
answer: The same guests, row for row
explanation: >-
  A random-number generator that starts from the same seed gives the same sequence, so every choice it makes is the
  same. That is why `main.py` can print "The same seed gives the same table: True".
```

```question
id: why-example-com
prompt: Why does the lesson build every email address at example.com instead of using Faker's free_email()?
options:
  - Because example.com addresses are shorter
  - Because example.com is reserved for examples, so no real mailbox can exist there, while free_email() uses real services such as gmail.com
  - Because Faker cannot make email addresses
answer: Because example.com is reserved for examples, so no real mailbox can exist there, while free_email() uses real services such as gmail.com
explanation: >-
  A made-up address at a real service can belong to a real person. An address at a reserved domain cannot, whatever
  its name part is. `main.py` shows that all 1,000 free_email() addresses are at real services.
```

```question
id: phone-range
prompt: Which of these numbers is safe to put in an invented guest's row?
options:
  - "07700 900123"
  - "07700 123456"
  - "07911 900123"
answer: "07700 900123"
explanation: >-
  Ofcom keeps 07700 900000 to 07700 900999 for drama and examples, so none of them rings a real phone. The other two
  are ordinary mobile numbers that could belong to someone.
```

```question
id: why-check-rules
prompt: In your own words, why check every invented row against the hotel's rules, when the generator is written to keep them?
answer: The check is the evidence that the generator keeps the rules, and it keeps proving it when someone changes the generator later. A table that breaks the rules would test the screen on rows it never meets in use.
explanation: >-
  A generator that looks right can still be wrong, for example by drawing guests from the wrong room's capacity. A
  check that runs on every row turns "it should be fine" into "0 rows break a rule".
```

## Hands-on

`main.py` sets up Faker and numpy from one seed for you in `invent_guests`. Write four functions, and read `test_main.py` first, because the tests are the specification:

- `email_for(name, number)`: keep only the letters and spaces of the name, lower-case it, join its words with "." and add the number as four digits, at example.com. `re.sub(r"[^a-z ]", "", text)` removes everything except lower-case letters and spaces, and `f"{number:04d}"` writes 7 as "0007".
- `drama_phone(rng)`: "07700 900" followed by three digits drawn with `rng.integers(0, 1000)`.
- `invent_guest(fake, rng, number)`: one row with the keys `guest_id`, `name`, `email`, `phone`, `room_type`, `guests` and `nights`, as the docstring describes. Draw the room first, because it decides how many guests fit.
- `problems(row)`: the list of rules that a row breaks, with the messages in the docstring.

Press **Run tests**, and use **Compare** when you are stuck.

**Then run it.** In a second terminal, from the `course` folder:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/10
python main.py
```

It prints three invented guests, such as `Brandon Wells` at `brandon.wells.0001@example.com` and `07700 900684`. Of the 1,000 guests, 0 break a rule and all 1,000 email addresses are different. The rooms come out as 597 standard, 304 deluxe and 99 suites, close to the shares of 60%, 30% and 10%. The same seed gives the same table: True. **Experiment:** change `GUEST_SEED` to 8 and run it again. The guests change, the counts of each room change a little, and still 0 rows break a rule.

One number in the output is a warning: the average stay is 7.6 nights. Every stay from 1 to 14 nights is equally likely in this generator, and at a real hotel most stays are short. Each row keeps the rules, and the table as a whole does not look like the real thing. Step 1.3 measures exactly that.

## Recap and next

You invented a repeatable table from a seed, used Faker for names and your own generators for contact details that can never reach a real person, and checked every row against the hotel's rules. **Next:** step 1.2 invents text, guest reviews, with a small model on your own computer, and checks every reply before it is kept.
