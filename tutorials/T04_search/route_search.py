r"""T04 Part A: blind search on the Lecture 4 map (BFS and DFS).

The map from Lecture 4. You start at Home and want to reach School.

        Shop ----6 km---- School
       /  |                 |
  2 km    3 km            2 km
     /    |                 |
  Home    |                 |
     \    |                 |
  4 km    |                 |
       \  |                 |
        Park ----1 km---- Library

The problem is already formulated for you in the RouteProblem class, using
the five parts from the lecture. You complete bfs() and dfs().

Both searches follow the same loop from the lecture:
  1. Put the start in the frontier.
  2. Take one path out of the frontier.
  3. If its last place was visited before, skip it.
     Otherwise mark it visited and test it: goal? stop and return.
  4. Expand it: for every action, make a new path to a place that is not
     visited yet, and add it to the frontier.
The ONLY difference: BFS takes the OLDEST path (a queue, first in first out),
DFS takes the NEWEST path (a stack, last in first out).

Run it:   python tutorials/T04_search/route_search.py
"""

from collections import deque
from dataclasses import dataclass, field

# Each place lists its neighbours IN THIS ORDER, with the road length in km.
ROADS = {
    "Home":    {"Shop": 2, "Park": 4},
    "Shop":    {"Home": 2, "Park": 3, "School": 6},
    "Park":    {"Home": 4, "Shop": 3, "Library": 1},
    "Library": {"Park": 1, "School": 2},
    "School":  {"Shop": 6, "Library": 2},
}


class RouteProblem:
    """The route problem in the five parts from the lecture. Done for you."""

    def __init__(self, roads: dict, start: str, goal: str):
        self.roads = roads
        self.initial_state = start              # 1. initial state
        self.goal = goal

    def actions(self, state: str) -> list[str]:  # 2. actions: drive to a neighbour
        return list(self.roads[state])

    def result(self, state: str, action: str) -> str:  # 3. transition model
        return action                           # "drive to Shop" puts you at Shop

    def goal_test(self, state: str) -> bool:     # 4. goal test
        return state == self.goal

    def step_cost(self, state: str, action: str) -> float:  # 5. path cost, one road
        return self.roads[state][action]

    def path_cost(self, path: list[str]) -> float:
        """Total km of a path such as ["Home", "Shop", "School"]."""
        return sum(self.step_cost(a, b) for a, b in zip(path, path[1:]))


@dataclass
class SearchResult:
    path: list[str] | None                         # e.g. ["Home", "Shop", "School"], or None
    visit_order: list[str] = field(default_factory=list)  # places in the order they were visited
    max_frontier: int = 0                          # the largest the frontier ever got


def bfs(problem: RouteProblem) -> SearchResult:
    """Breadth-first search. The frontier is a QUEUE of paths.

    A path is a list of places, e.g. ["Home", "Shop"]. Its last place is
    where the path ends.
    """
    frontier = deque([[problem.initial_state]])  # a queue holding one path
    visited = set()
    visit_order = []
    max_frontier = len(frontier)

    while frontier:
        # TODO 1: take the OLDEST path from the frontier.
        #         Hint: deque has popleft().
        # TODO 2: let state be the last place on that path.
        #         If state is in visited, `continue` (skip it).
        # TODO 3: add state to visited and append it to visit_order.
        # TODO 4: if problem.goal_test(state), return
        #         SearchResult(path, visit_order, max_frontier).
        # TODO 5: for each action in problem.actions(state):
        #           child = problem.result(state, action)
        #           if child is not visited, append path + [child] to the frontier.
        # TODO 6: update max_frontier with max(max_frontier, len(frontier)).
        raise NotImplementedError("Complete bfs")

    return SearchResult(None, visit_order, max_frontier)  # frontier empty: no solution


def dfs(problem: RouteProblem) -> SearchResult:
    """Depth-first search. The frontier is a STACK of paths.

    Push the children in REVERSED order, so that the FIRST neighbour in
    ROADS ends up on top of the stack and is taken first (left child first,
    as in the lecture).
    """
    frontier = [[problem.initial_state]]  # a Python list used as a stack
    visited = set()
    visit_order = []
    max_frontier = len(frontier)

    while frontier:
        # TODO: the same six steps as bfs(), with two differences:
        #   - take the NEWEST path: frontier.pop()
        #   - loop over reversed(problem.actions(state)) when you add children
        raise NotImplementedError("Complete dfs")

    return SearchResult(None, visit_order, max_frontier)


# ---------------------------------------------------------------------------
# Done for you. Read it, but you do not need to change it.
# ---------------------------------------------------------------------------

def report(name: str, problem: RouteProblem, result: SearchResult) -> None:
    print(f"{name}")
    print(f"  visit order : {' -> '.join(result.visit_order)}")
    print(f"  visits      : {len(result.visit_order)}")
    print(f"  max frontier: {result.max_frontier}")
    if result.path is None:
        print("  no path found")
    else:
        print(f"  path found  : {' -> '.join(result.path)}  ({problem.path_cost(result.path):g} km)")


if __name__ == "__main__":
    problem = RouteProblem(ROADS, "Home", "School")
    report("BFS", problem, bfs(problem))
    print()
    report("DFS", problem, dfs(problem))
