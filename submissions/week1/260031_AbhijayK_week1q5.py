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
    # TODO (you may reuse your function from q4_nash_equilibria.py)
    p1 = p1_best_responses(payoffs)
    p2 = p2_best_responses(payoffs)
    pure_nash = []
    for i in p1:
        if i in p2:
            pure_nash.append(i)
    return pure_nash

def p1_best_responses(payoffs):
    """For each column j, return the set of rows that maximise Player 1's payoff."""
    # TODO
    result=[]
    for i in range(0,2):
        if payoffs[0][i][0]>payoffs[1][i][0]:
            result.append((0,i))
        elif payoffs[0][i][0]==payoffs[1][i][0]:
            result.append((0,i))
            result.append((1,i))
        else:
            result.append((1,i))
    return result

def p2_best_responses(payoffs):
    """For each row i, return the set of columns that maximise Player 2's payoff."""
    # TODO
    result = []
    for i in range(0, 2):
        if payoffs[i][0][1] > payoffs[i][1][1]:
            result.append((i,0))
        elif payoffs[i][0][1]==payoffs[i][1][1]:
            result.append((i,0))
            result.append((i,1))
        else:
            result.append((i, 1))
    return result

# ---- (b) Dominant strategies -----------------------------------------------
def dominant_strategies(payoffs):
    """Return (p1_dominant_row or None, p2_dominant_col or None)."""
    # TODO
    if payoffs[0][0][0]>payoffs[1][0][0] and payoffs[0][1][0]>payoffs[1][1][0]:
        p1_dominant_row=0
    elif payoffs[0][0][0]<payoffs[1][0][0] and payoffs[0][1][0]<payoffs[1][1][0]:
        p1_dominant_row=1
    else:
        p1_dominant_row=None

    if payoffs[0][0][1]>payoffs[0][1][1] and payoffs[1][0][1]>payoffs[1][1][1]:
        p2_dominant_col=0
    elif payoffs[0][0][1]<payoffs[0][1][1] and payoffs[1][0][1]<payoffs[1][1][1]:
        p2_dominant_col=1
    else:
        p2_dominant_col=None

    return(p1_dominant_row, p2_dominant_col)


# ---- (c), (d) Multiple equilibria / coordination ---------------------------
# TODO: use pure_nash results to identify games with more than one equilibrium,
#       and the game where coordination is needed to reach the best outcome.
def multiple_equilibria(name, payoffs):
    res=pure_nash(payoffs)
    if len(res)>1:
        print(name,'has multiple Nash Equilibria')
    else:
        print(name,'doesnt have multiple Nash Equilibria')

def coordination_strategy(name, payoffs):
    res=pure_nash(payoffs)
    if len(res)>1:
        if payoffs[res[0][0]][res[0][1]][0]>payoffs[res[1][0]][res[1][1]][0] and payoffs[res[0][0]][res[0][1]][1]>payoffs[res[1][0]][res[1][1]][1]:
            print(name,'has coordination strategy')
        elif payoffs[res[0][0]][res[0][1]][0]<payoffs[res[1][0]][res[1][1]][0] and payoffs[res[0][0]][res[0][1]][1]<payoffs[res[1][0]][res[1][1]][1]:
            print(name, 'has coordination strategy')
        else:
            print(name,'doesnt have coordination strategy')
    else:
        print(name,'doesnt have coordination strategy')

# ---- (e) Why Nash Equilibrium need not be socially optimal -----------------
# TODO: write your explanation here as a comment, with reference to Game A.
# The Nash Equilibrium for game A is the situation where both the prisoners
# blame each other, but socially optimal one is where they both keep quiet and
# both take the lower sentences. Nash Equilibrium provides the best answer (safe for us)
# but always not socially optimal answer.

# ---- (f) Comparison table --------------------------------------------------
TABLE_COLUMNS = [
    "Game",
    "Dominant strategies",
    "Number of pure Nash Equilibria",
    "Whether cooperation is beneficial",
    "Main strategic challenge",
]


def print_comparison_table():
    # TODO: build and print the table using TABLE_COLUMNS
        extra_info = {
            "A (Prisoner's Dilemma)": (
                "Yes",
                "Temptation to defect / overcoming dominant strategy"
            ),
            "B (Battle of the Sexes)": (
                "Yes",
                "Coordinating with conflicting preferences"
            ),
            "C (Stag Hunt)": ("Yes", "Trust / risk of coordinating on (S, S)"),
        }

        header = (
            f"{TABLE_COLUMNS[0]:<25} | "
            f"{TABLE_COLUMNS[1]:<20} | "
            f"{TABLE_COLUMNS[2]:<31} | "
            f"{TABLE_COLUMNS[3]:<33} | "
            f"{TABLE_COLUMNS[4]}"
        )
        print("\n" + header)
        print("-" * len(header))

        for name, (payoffs, rows, cols) in GAMES.items():
            p1_dom, p2_dom = dominant_strategies(payoffs)
            if p1_dom is not None and p2_dom is not None:
                dom_str = f"P1: {rows[p1_dom]}, P2: {cols[p2_dom]}"
            elif p1_dom is not None:
                dom_str = f"P1: {rows[p1_dom]}, P2: None"
            elif p2_dom is not None:
                dom_str = f"P1: None, P2: {cols[p2_dom]}"
            else:
                dom_str = "None"

            num_ne = len(pure_nash(payoffs))
            coop, challenge = extra_info[name]

            print(
                f"{name:<25} | "
                f"{dom_str:<20} | "
                f"{num_ne:<31} | "
                f"{coop:<33} | "
                f"{challenge}"
            )


def main():
    for name, (payoffs, rows, cols) in GAMES.items():
        print(f"Game {name}")
        # TODO: print equilibria and dominant strategies
        eq = pure_nash(payoffs)
        print("  Pure NE:", [(rows[r], cols[c]) for r, c in eq])
        p1_dom, p2_dom = dominant_strategies(payoffs)
        print(
            "  Dominant:", rows[p1_dom] if p1_dom is not None else None,
            cols[p2_dom] if p2_dom is not None else None
        )
        multiple_equilibria(name, payoffs)
        coordination_strategy(name, payoffs)
        print()
    print_comparison_table()

if __name__ == "__main__":
    main()
