# T06 · Answers

**Name:**
**Student ID:**
**Course code:**

## Question 1 · Heuristics

1. How Shop can be 2 km away in a straight line but 6 km by road:

   (your answer)

2. Admissibility check

   | Place | STRAIGHT_LINE h | Real cheapest road km to School | h ≤ real? |
   |---|---|---|---|
   | Home | 4 | | |
   | Market | 7 | | |
   | Shop | 2 | | |
   | Park | 3 | | |
   | Library | 2 | | |
   | School | 0 | | |

3. Shop set to 9: admissible or not, and what could go wrong:

   (your answer)

## Question 2 · Check results

```text
(paste the output of check_informed_search.py here)
```

## Question 3 · Run and compare

```text
(paste the output of informed_search.py here)
```

| | UCS | Greedy | A* |
|---|---|---|---|
| Visit order | | | |
| Number of visits | | | |
| Path found | | | |
| Length in km | | | |

1. Why greedy chose Shop first, and why that cost 1 km:

   (your answer)

2. A*’s score for Market compared with the finishing path:

   (your answer)

3. Which search your T04 suggestion was, and what A* becomes when every h is 0:

   (your answer)

## Question 4 · Check results

```text
(paste the output of check_annealing.py here)
```

```text
(paste the output of annealing.py here)
```

## Question 5 · Explain it, then connect it to your assignment

1. Why the frozen run stopped at post 2 but the hot run reached post 12:

   (your answer)

2. Why annealing must remember the best post it has seen:

   (your answer)

3. Is annealing guaranteed to find the best answer? Two changes that help:

   (your answer)

4. A local search for the reading list (state, neighbour, objective, keeping C1 to C6):

   (your answer)

5. What the Lecture 5 bound shares with an admissible heuristic, and why skipping is safe:

   (your answer)

---

## AI use declaration

Tick one and describe briefly. Be honest: using AI is allowed, hiding it is not.

- [ ] I did not use any AI tool for this tutorial.
- [ ] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool | What I asked or accepted | What I changed or checked myself |
|---|---|---|---|
| | | | |
