# T01 · Answers

**Name: Chong Kai Sen**
**Student ID: QIU-202410-007905**
**Course code: BCS2143**

## Question 1 · PEAS for the smart irrigation controller

| PEAS                          | Your answer (at least two items each)                                |
| ----------------------------- | -------------------------------------------------------------------- |
| **P**erformance measure | Healthy plants, Minimize water use                                   |
| **E**nvironment         | Campus garden zones, Plants and soil, Local weather                  |
| **A**ctuators           | Open or close each zone's water valve, Set watering time or duration |
| **S**ensors             | Soil-moisture sensors, Weather-forecast data                         |

## Question 2 · Environment properties

| Property                      | Your choice          | Reason (one line)                                                                                                                  |
| ----------------------------- | -------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Fully or partially observable | Partially observable | The sensors measure moisture only at certain spots, so the controller cannot know the exact condition of every part of the garden. |
| Single or multi-agent         | Single-agent         | The irrigation controller is the only decision-making agent specified in the scenario.                                             |
| Deterministic or stochastic   | Stochastic           | Weather and soil conditions can change unpredictably, so the exact result of watering is uncertain.                                |
| Episodic or sequential        | Sequential           | Each watering decision affects future soil moisture and later decisions.                                                           |
| Static or dynamic             | Dynamic              | Soil moisture and weather can change over time while the controller is operating.                                                  |
| Discrete or continuous        | Continuous           | Soil moisture and time can vary across a continuous range, even though valves switch on and off.                                   |

## Question 3 · Model-based agent

Paste the output of `check_model_based_agent.py`:

```text
PASS  Dirty square is cleaned
PASS  Moves on while B is unknown
PASS  Cleans A, moves, finds B clean, stops
PASS  Starts in B, cleans both, stops
```

In one or two sentences: what does the internal state let this agent do that the simple reflex agent in T00 cannot?

(your answer)

---

## AI use declaration

- [ ] I did not use any AI tool for this tutorial.
- [X] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool           | What I asked or accepted        | What I changed or checked myself |
| -------- | -------------- | ------------------------------- | -------------------------------- |
| 1        | Github Copilot | Asked to Reparaphrase the verbs | Own Ideas.                       |
