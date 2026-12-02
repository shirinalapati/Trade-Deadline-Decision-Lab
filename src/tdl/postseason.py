"""A deliberately simple October model for clubs that were near-certain playoff teams.

Playoff leverage is ~0 for a club already at ~100% playoff odds, so rest-of-season WAR
has little *regular-season* value to it. What such a club buys is a better chance to win
short series. We approximate that with exact series probabilities:

* baseline per-game win probability against a typical playoff opponent (``p_game``);
* a starting pitcher changes the win probability only in the games he starts;
* an everyday player shifts every game by his WAR-per-game edge over the club's
  alternative.

The output is a change in championship probability. We report it as a coarse range and
pair it with a break-even "value of a title" rather than asserting what a title is worth.
"""
from __future__ import annotations

from functools import lru_cache
from itertools import product


def series_win_prob(game_probs: list[float]) -> float:
    """P(win a best-of-n series) given the win probability of each potential game."""
    n = len(game_probs)
    need = n // 2 + 1

    @lru_cache(maxsize=None)
    def f(i: int, w: int, l: int) -> float:
        if w == need:
            return 1.0
        if l == need:
            return 0.0
        p = game_probs[i]
        return p * f(i + 1, w + 1, l) + (1 - p) * f(i + 1, w, l + 1)

    return f(0, 0, 0)


def path_prob(rounds: list[int], p_game: float, boost_games: dict[int, set[int]] | None = None,
              boost: float = 0.0, everyday_edge: float = 0.0) -> float:
    """Probability of winning every round in ``rounds`` (series lengths, e.g. [5, 7, 7]).

    ``boost_games`` maps round index -> set of game numbers (0-based) started by the ace;
    those games get ``+boost``. ``everyday_edge`` is added to every game.
    """
    total = 1.0
    for r, n in enumerate(rounds):
        probs = []
        for g in range(n):
            p = p_game + everyday_edge
            if boost_games and g in boost_games.get(r, set()):
                p += boost
            probs.append(min(max(p, 0.01), 0.99))
        total *= series_win_prob(probs)
    return total


def ace_title_delta(p_game: float = 0.55, runs_saved_per_start: float = 1.0,
                    runs_per_win: float = 10.0, bye: bool = True) -> dict:
    """Change in title probability from adding an ace who starts G1 and G4/G5 of each round."""
    boost = runs_saved_per_start / runs_per_win
    rounds = [5, 7, 7] if bye else [3, 5, 7, 7]
    starts = {i: ({0, 3} if n == 5 else {0, 4} if n == 7 else {0}) for i, n in enumerate(rounds)}
    base = path_prob(rounds, p_game)
    with_ace = path_prob(rounds, p_game, starts, boost)
    return {"p_title_base": base, "p_title_with": with_ace, "delta": with_ace - base,
            "per_start_boost": boost}


def everyday_title_delta(p_game: float = 0.52, war_edge_per_162: float = 1.4,
                         rounds: list[int] | None = None) -> dict:
    """Change in title probability from an everyday player with a WAR edge (per 162 games)
    over the club's alternative. Catchers start ~85% of games; pass a reduced edge."""
    rounds = rounds or [3, 5, 7, 7]
    edge = war_edge_per_162 / 162
    base = path_prob(rounds, p_game)
    with_p = path_prob(rounds, p_game, everyday_edge=edge)
    return {"p_title_base": base, "p_title_with": with_p, "delta": with_p - base,
            "per_game_edge": edge}


def scenario_grid() -> list[dict]:
    """Low / central / high cases used in the report."""
    out = []
    for label, p, runs in (("low", 0.53, 0.7), ("central", 0.55, 1.0), ("high", 0.57, 1.3)):
        out.append({"case": label, **ace_title_delta(p, runs)})
    return out
