"""T04 Part B: search in complex environments, local search by hill climbing.

Sometimes the path does not matter, only where you end up. Local search
keeps ONE current state and moves to a better neighbour until no
neighbour is better. It uses almost no memory, but it can get stuck.

The problem: a hiking trail has 15 marker posts, numbered 0 to 14.
HEIGHTS[i] is the height of post i in tens of metres. You want to stand at
the HIGHEST post, but it is foggy: from any post you can only see the
heights of the posts directly next to it (i - 1 and i + 1).

    height
      15 |                                      #
      12 |                       #              #  #
       9 |                    #  #  #     #  #  #  #
       6 |        #        #  #  #  #  #  #  #  #  #  #
       3 |     #  #  #  #  #  #  #  #  #  #  #  #  #  #
         +----------------------------------------------
     post   0  1  2  3  4  5  6  7  8  9 10 11 12 13 14
   height   2  4  7  5  3  6  9 12 10  8  9 11 15 13  6

(The bars are rounded down. Use the exact heights on the last line.)

You complete hill_climb() and random_restart().

Run it:   python tutorials/T04_search/hill_climb.py
"""

from dataclasses import dataclass, field

HEIGHTS = [2, 4, 7, 5, 3, 6, 9, 12, 10, 8, 9, 11, 15, 13, 6]
RESTART_STARTS = [0, 4, 9, 14]   # fixed "random" starts, so everyone gets the same answer


@dataclass
class ClimbResult:
    path: list[int] = field(default_factory=list)   # posts visited, start first, e.g. [0, 1, 2]
    peak: int = 0                                   # the post where the climb stopped
    height: int = 0                                 # HEIGHTS at that post
    evaluations: int = 0                            # how many neighbour heights were looked at


def neighbours(heights: list[int], post: int) -> list[int]:
    """The posts next to this one, left first. Done for you."""
    return [p for p in (post - 1, post + 1) if 0 <= p < len(heights)]


def hill_climb(heights: list[int], start: int) -> ClimbResult:
    """Steepest-ascent hill climbing from start.

    Each step:
      1. Look at every neighbour of the current post. Add 1 to evaluations
         for each neighbour you look at.
      2. Pick the HIGHEST neighbour. If two are equally high, pick the left one.
      3. If that neighbour is NOT higher than the current post, stop: you are
         on a peak (maybe only a local one). Otherwise move there.
    """
    current = start
    path = [start]
    evaluations = 0

    # A real uphill climb visits each post at most once, so this limit only
    # stops a climb that goes round in circles (a bug).
    while len(path) <= len(heights):
        # TODO 1: get the neighbours of current, and add len(...) to evaluations.
        # TODO 2: best = the neighbour with the highest height (left one on a tie).
        #         Hint: max(posts, key=lambda p: heights[p]) returns the FIRST
        #         highest, which is the left one because neighbours() lists left first.
        # TODO 3: if heights[best] <= heights[current], break out of the loop.
        # TODO 4: otherwise move: current = best, and append it to path.
        raise NotImplementedError("Complete hill_climb")

    return ClimbResult(path, current, heights[current], evaluations)


def random_restart(heights: list[int], starts: list[int]) -> tuple[ClimbResult, int]:
    """Run hill_climb from every start and keep the highest peak found.

    Returns (best_result, total_evaluations), where total_evaluations adds
    up the evaluations of ALL the climbs. If two climbs reach equally high
    peaks, keep the earlier one.
    """
    # TODO: loop over starts, call hill_climb, keep the result with the
    #       highest .height, and add up every result's .evaluations.
    raise NotImplementedError("Complete random_restart")


# ---------------------------------------------------------------------------
# Done for you. Read it, but you do not need to change it.
# ---------------------------------------------------------------------------

def report(label: str, result: ClimbResult) -> None:
    path = " -> ".join(str(p) for p in result.path)
    print(f"{label:<20} path {path:<22} stops at post {result.peak:>2} "
          f"(height {result.height:>2})   evaluations={result.evaluations}")


if __name__ == "__main__":
    for start in RESTART_STARTS:
        report(f"Climb from post {start}", hill_climb(HEIGHTS, start))
    best, total = random_restart(HEIGHTS, RESTART_STARTS)
    print()
    print(f"Random restart from {RESTART_STARTS}: best peak is post {best.peak} "
          f"(height {best.height}), total evaluations={total}")
    print(f"Highest post on the whole trail: {max(range(len(HEIGHTS)), key=lambda p: HEIGHTS[p])}")
