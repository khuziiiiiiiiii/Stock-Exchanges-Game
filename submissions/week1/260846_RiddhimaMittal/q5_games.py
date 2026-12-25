
"""
Question 5: Comparing the Prisoner's Dilemma, Battle of the Sexes and Stag Hunt.

Payoff matrix format: payoffs[row][col] = (player1_payoff, player2_payoff)
"""

# ---- Game A: Prisoner's Dilemma (P1: Q/F, P2: Q/F) -------------------------

GAME_A = [
    [(2, 2), (0, 3)],
    [(3, 0), (1, 1)],
]
A_ROWS, A_COLS = ["Q", "F"], ["Q", "F"]


# ---- Game B: Battle of the Sexes (P1: B/S, P2: B/S) ------------------------

GAME_B = [
    [(2, 1), (0, 0)],
    [(0, 0), (1, 2)],
]
B_ROWS, B_COLS = ["B", "S"], ["B", "S"]


# ---- Game C: Stag Hunt (P1: S/H, P2: S/H) ----------------------------------

GAME_C = [
    [(3, 3), (0, 2)],
    [(2, 0), (2, 2)],
]
C_ROWS, C_COLS = ["S", "H"], ["S", "H"]


GAMES = {
    "A (Prisoner's Dilemma)": (GAME_A, A_ROWS, A_COLS),
    "B (Battle of the Sexes)": (GAME_B, B_ROWS, B_COLS),
    "C (Stag Hunt)": (GAME_C, C_ROWS, C_COLS),
}


# ---- (a) Pure-strategy Nash Equilibria -------------------------------------

def pure_nash(payoffs):
    """Return list of (row, col) index pairs that are pure Nash Equilibria."""

    equilibria = []

    for i in range(2):
        for j in range(2):
            p1 = payoffs[i][j][0]
            p2 = payoffs[i][j][1]

            p1_best = all(
                p1 >= payoffs[r][j][0]
                for r in range(2)
            )
            p2_best = all(
                p2 >= payoffs[i][c][1]
                for c in range(2)
            )
            if p1_best and p2_best:
                equilibria.append((i, j))

    return equilibria


# ---- (b) Dominant strategies -----------------------------------------------

def dominant_strategies(payoffs):
    """Return (p1_dominant_row or None, p2_dominant_col or None)."""

    p1_best = []
    p2_best = []

    for j in range(2):
        maximum = max(payoffs[i][j][0] for i in range(2))
        best_rows = {
            i for i in range(2)
            if payoffs[i][j][0] == maximum
        }
        p1_best.append(best_rows)
        
    for i in range(2):
        maximum = max(payoffs[i][j][1] for j in range(2))
        best_cols = {
            j for j in range(2)
            if payoffs[i][j][1] == maximum
        }
        p2_best.append(best_cols)

    p1_common = set.intersection(*p1_best)
    p2_common = set.intersection(*p2_best)

    p1_dominant = next(iter(p1_common)) if len(p1_common) == 1 else None
    p2_dominant = next(iter(p2_common)) if len(p2_common) == 1 else None

    return p1_dominant, p2_dominant


# ---- (c), (d) Multiple equilibria / coordination ---------------------------

# A game has multiple pure Nash Equilibria if len(pure_nash(payoffs)) > 1.
#
# Stag Hunt requires coordination to achieve the mutually preferred outcome (S, S), which gives both players a payoff of 3.
# Battle of the Sexes also requires coordination, but players disagree about which coordinated outcome they prefer.


# ---- (e) Why Nash Equilibrium need not be socially optimal -----------------

# A Nash Equilibrium is an outcome where no player can improve their payoff by changing their action alone. However, this does not mean that the total payoff of both players is maximised. In the Prisoner's Dilemma, (F, F) is the Nash Equilibrium and gives both players a payoff of (1, 1), with a total payoff of 2.  However, mutual cooperation at (Q, Q) gives (2, 2), with a total payoff of 4. Thus, the Nash Equilibrium is stable but not socially optimal.


# ---- (f) Comparison table --------------------------------------------------

TABLE_COLUMNS = [
    "Game",
    "Dominant strategies",
    "Number of pure Nash Equilibria",
    "Whether cooperation is beneficial",
    "Main strategic challenge",
]


def print_comparison_table():

    table_data = []

    challenges = {
        "A (Prisoner's Dilemma)": "Individual vs collective interest",
        "B (Battle of the Sexes)": "Coordination with different preferences",
        "C (Stag Hunt)": "Trust and coordination",
    }

    for name, (payoffs, rows, cols) in GAMES.items():

        equilibria = pure_nash(payoffs)

        p1, p2 = dominant_strategies(payoffs)

        p1_label = rows[p1] if p1 is not None else "None"
        p2_label = cols[p2] if p2 is not None else "None"

        dominant = f"P1: {p1_label}, P2: {p2_label}"
        num_ne = len(equilibria)
        cooperation = "Yes"

        table_data.append([
            name,
            dominant,
            num_ne,
            cooperation,
            challenges[name]
        ])

    print("\nCOMPARISON TABLE")
    print("-" * 115)

    print(" | ".join(TABLE_COLUMNS))
    print("-" * 115)

    for row in table_data:
        print(" | ".join(str(item) for item in row))

    print("-" * 115)


# ---- Main function ---------------------------------------------------------

def main():

    for name, (payoffs, rows, cols) in GAMES.items():

        print("\nGame", name)

        equilibria = pure_nash(payoffs)
        if equilibria:
            print("Pure-strategy Nash Equilibria:")

            for i, j in equilibria:
                print(
                    (rows[i], cols[j]),
                    "Payoffs:", payoffs[i][j]
                )
        else:
            print("No pure-strategy Nash Equilibrium.")
        p1, p2 = dominant_strategies(payoffs)
        print(
            "Player 1 dominant strategy:",
            rows[p1] if p1 is not None else "None"
        )
        print(
            "Player 2 dominant strategy:",
            cols[p2] if p2 is not None else "None"
        )

        if len(equilibria) > 1:
            print("This game has multiple pure Nash Equilibria.")
    print_comparison_table()


if __name__ == "__main__":
    main()
