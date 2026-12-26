# Is it realistic? Compare to the shape of real data

## Concept

Step 1.1's guests kept every rule, row by row, and still gave an average stay of 7.6 nights, where most real stays are short. That is the trap of invented data: every row can be valid while the table as a whole looks nothing like the real one. A booking screen tested on it meets long stays far too often, and a report tested on it shows totals that no real month would.

So the team compares the invented table with the **reference**: the real table, which they may study and may not copy. Here the reference is Harbour View Hotel's table of 2,000 past stays, in `course_support/reference.py`. It is invented too, because this course has no real data, and it plays the part of the real table. The comparison asks two questions, each with a number: is every column **spread** the same way as in the reference, and do the columns **move together** as they do in the reference?

## Theory

**A distribution is how a column's values are spread.** Which values are common and which are rare: in the reference, most stays last 1 to 4 nights and a few last a week or more. Two columns can have the same average and very different spreads, so an average alone is not enough.

**The cumulative share.** For any value x, the **cumulative share** of a column is the share of its values that are at most x: the share of stays of at most 3 nights, say. Draw it for every x and you get a curve that climbs from 0 to 1, and two columns with the same distribution have the same curve.

**The Kolmogorov-Smirnov distance** is the largest gap between two such curves, at any value: a number from 0 (the same curve) to 1 (no overlap at all). It is named after the two mathematicians who studied it. For the naive generator's stays and the reference's, the largest gap is at 5 nights: far more of the reference's stays are 5 nights or fewer.

**The test, and its p-value.** Two samples from the same process never match exactly; chance alone leaves a small gap. The **Kolmogorov-Smirnov test** asks how often a gap at least this big would come up by chance if the two samples came from the same process. That frequency is the **p-value**, from 0 to 1. A large p-value means "a gap like this is common by chance, so there is no evidence that the shapes differ". A small one means "a gap like this would be rare by chance, so the shapes probably do differ". This lesson fails a column when its p-value is below 0.01 (`ALPHA`, a choice): less than 1 time in 100 by chance. scipy's [`stats.ks_2samp`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ks_2samp.html) runs the test, and you write the distance yourself to see that it is just the largest gap. Two cautions: a p-value is not the chance that the invented data is right, and on columns of whole numbers, such as nights, the test is cautious and says "differ" less often than it should.

**A correlation is how two columns move together.** The **correlation** (here, Pearson's correlation) is a number from −1 to 1: near 1 when one column is high wherever the other is high, near 0 when they are unrelated, and near −1 when one is high wherever the other is low. In the reference, groups of more guests book further ahead (0.44), stays booked further ahead last longer (0.65), and more guests pay more per night (0.60). A generator that invents columns without linking them gets the correlations wrong, however good each column looks: near 0 for columns that share nothing, such as nights and lead time, and only partly right where two columns both depend on a third, as guests and price both depend on the room here. A test of "families who book early" would then find none. numpy's [`np.corrcoef`](https://numpy.org/doc/stable/reference/generated/numpy.corrcoef.html) computes it. This lesson fails a pair of columns when its correlation is more than 0.1 away from the reference's (`MAX_CORRELATION_GAP`, a choice).

**Two generators.** `main.py` holds both, ready-made:

- `naive_stays` is step 1.1's quick way: the room is drawn at the reference's shares, every other allowed value is equally likely, and only guests and price are tied to the room.
- `shaped_stays` learns the shape from **summaries** of the reference, never its rows: the share of each room and of each number of guests, the average lead time for each number of guests, and straight-line fits for nights and price. Learning from summaries, not copying rows, is also what keeps real people out of invented data; the planned leak check tests that.

## Check questions

```question
id: valid-not-realistic
prompt: Every row of an invented table keeps the hotel's rules. What does that prove?
options:
  - That the table is realistic
  - Only that each row is possible; the table as a whole can still be spread differently from the real one
  - That no real person is in it
answer: Only that each row is possible; the table as a whole can still be spread differently from the real one
explanation: >-
  The naive generator keeps every rule, and its stays average 7.6 nights against the reference's 3.0. Rules check
  rows; distributions and correlations check the table.
```

```question
id: read-a-p-value
prompt: A column's Kolmogorov-Smirnov test gives a p-value of 0.5. What does that mean?
options:
  - There is a 50% chance that the invented column is correct
  - A gap this big between the two columns would come up by chance about half the time if they had the same shape, so there is no evidence that they differ
  - Half of the values are wrong
answer: A gap this big between the two columns would come up by chance about half the time if they had the same shape, so there is no evidence that they differ
explanation: >-
  A p-value says how surprising the gap would be if the shapes were the same. 0.5 is not surprising at all, so the
  column passes. It is never the chance that the data is right.
```

```question
id: ks-by-hand
prompt: One sample is 1, 2, 3, 4 and the other is 3, 4, 5, 6. What is their Kolmogorov-Smirnov distance?
options:
  - "0.5: at 2, half of the first sample is at most 2 and none of the second"
  - "2: the averages differ by 2"
  - "0: they share the values 3 and 4"
answer: "0.5: at 2, half of the first sample is at most 2 and none of the second"
explanation: >-
  The cumulative shares at 1 to 6 are 0.25, 0.5, 0.75, 1, 1, 1 and 0, 0, 0.25, 0.5, 0.75, 1. The largest gap
  is 0.5, at 2 (and again at 3 and 4). The distance is a share, from 0 to 1, never in the column's units.
```

```question
id: why-correlations
prompt: In your own words, why is checking each column on its own not enough?
answer: Columns in real data move together, such as bigger groups booking further ahead. A generator can match every column's spread and still make them unrelated, and anything that depends on two columns together, such as a test of early-booking families, would then be wrong. Correlations check the pairs.
explanation: >-
  The naive generator's guests column passes on its own (p = 1.0), and all six of its correlations are off by more
  than 0.1. The shaped generator passes both kinds of check.
```

## Hands-on

`main.py` gives you the two generators and the thresholds. Write four functions, and read `test_main.py` first, because the tests are the specification:

- `ks_distance(a, b)`: sort both samples, take every value that appears in either (`np.union1d`), find each sample's cumulative share at those values (`np.searchsorted(sorted_sample, values, side="right") / len(sorted_sample)` counts the values at most each one), and return the largest absolute difference. The tests check your answer against scipy's.
- `compare_column(sample, reference)`: the distance, the p-value from `stats.ks_2samp`, and whether the column passes.
- `correlation_gaps(sample, reference)`: for each of the six pairs of columns, how far the sample's correlation is from the reference's.
- `realism_report(sample, reference)`: both checks together, with a list of failures and a yes or no.

Press **Run tests**, and use **Compare** when you are stuck.

**Then run it.** In a second terminal, from the `course` folder:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/12
python main.py
```

The first line gives the reference's correlations: guests and lead time 0.44, nights and lead time 0.65, guests and price 0.60. The naive generator is not realistic. Its guests column passes (distance 0.011, p = 1.0), because it uses the room shares and capacities. Its stays average 7.6 nights against 3.0, a distance of 0.573; its lead times average 184.9 days against 42.0. Three columns fail with p = 0.0, and all six correlations fail: nights and lead time are off by 0.625, because the naive generator makes them unrelated. The shaped generator is realistic: every column passes, the smallest p-value is 0.499 for the price, and no correlation is off by more than 0.1. **Experiment:** set `ALPHA` to 0.6 and run it again. Now the shaped generator's price fails too: the stricter the threshold, the more a true match fails by chance. That is why the threshold is a named choice, set before you look at the results.

## Recap and next

You compared an invented table with a reference by its distributions, with the Kolmogorov-Smirnov distance and p-value, and by its correlations, and saw a generator that keeps every rule fail both. **Next:** the Module 1 recap goes over what each step solved; the planned leak check then checks the other half of the promise, that no real person has leaked into the invented data.
