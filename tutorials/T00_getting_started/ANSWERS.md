# T00 · Answers

**Name: Chong Kai Sen**
**Student ID: QIU-202410-007905**
**Course code: BCS2143**

## Question 1 · Environment check

```text
numpy       2.5.5
pandas      3.1.1
matplotlib  3.11.2
seaborn     0.13.2
sklearn     1.9.1
dotenv      installed

AI laboratory environment is ready.
```

## Question 2 · Check results

```text
PASS  percept=('A', 'Dirty')  expected='Suck'  got='Suck'
PASS  percept=('A', 'Clean')  expected='Right'  got='Right'
PASS  percept=('B', 'Dirty')  expected='Suck'  got='Suck'
PASS  percept=('B', 'Clean')  expected='Left'  got='Left'

4 of 4 checks passed.
```

## Question 3 · Explain it

1. Why is this a simple reflex agent and not a model-based agent?

   It is a simple reflex agent because it chooses an action using only its current location and the status of that square. Unlike a model-based agent, it does not remember past percepts or maintain an internal model of the world.
2. A situation where the agent behaves badly, and the extra information that would fix it:

   When both squares are clean, the agent keeps moving back and forth because it only knows the status of its current square. If it remembered the status of both squares and had a way to stop when both were clean, it could recognize that it had finished.

---

## AI use declaration

Tick one and describe briefly. Be honest: using AI is allowed, hiding it is not.

- [ ] I did not use any AI tool for this tutorial.
- [X] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool           | What I asked or accepted         | What I changed or checked myself |
| -------- | -------------- | -------------------------------- | -------------------------------- |
| 2        | Github Copilor | Where to replace the placeholder | Executable Code                  |
