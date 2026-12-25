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
    best_p1 = p1_best_responses(payoffs)
    best_p2 = p2_best_responses(payoffs)
    pure_nash = list(best_p1 & best_p2)
    return pure_nash

def p1_best_responses(payoffs):
    """For each column j, return the set of rows that maximise Player 1's payoff."""
    # TODO
    best = set()
    for j in range(len(payoffs[0])):
        p1_best = max(payoffs[i][j][0] for i in range(len(payoffs)))
        for i in range(len(payoffs)):
            if payoffs[i][j][0] == p1_best:
                best.add((i, j))

    return best

def p2_best_responses(payoffs):
    """For each row i, return the set of columns that maximise Player 2's payoff."""
    # TODO
    best = set()
    for i in range(len(payoffs)):
        p2_best = max(payoffs[i][j][1] for j in range(len(payoffs[0])))
        for j in range(len(payoffs[0])):
            if payoffs[i][j][1]==p2_best:
                best.add((i,j))
    return best            

# ---- (b) Dominant strategies -----------------------------------------------
def dominant_strategies(payoffs):
    """Return (p1_dominant_row or None, p2_dominant_col or None)."""
    # TODO
    best_p1 = list(p1_best_responses(payoffs))
    p1_dominant_row=best_p1[0][0]
    for i in range(len(best_p1)):
        if(best_p1[i][0]!=p1_dominant_row):
            p1_dominant_row=None
            break

    best_p2 = list(p2_best_responses(payoffs))
    p2_dominant_col=best_p2[0][1]
    for i in range(len(best_p2)):
        if(best_p2[i][1]!=p2_dominant_col):
            p2_dominant_col=None
            break
    return (p1_dominant_row,p2_dominant_col)


# ---- (c), (d) Multiple equilibria / coordination ---------------------------
# TODO: use pure_nash results to identify games with more than one equilibrium,
#       and the game where coordination is needed to reach the best outcome.
 # (c), (d) Multiple equilibria / coordination
mulitple_equilibrium = []
coordination_required= []
for name, (payoffs, rows, cols) in GAMES.items():
  pure_equilibriums = pure_nash(payoffs)
  if len(pure_equilibriums) > 1:

    mulitple_equilibrium.append((name))

    equilibrium_payoffs = [payoffs[r][c] for r, c in pure_equilibriums]
    if len(set(equilibrium_payoffs)) > 1:
        coordination_required.append(name)

print("multiple equilibriums: ",mulitple_equilibrium)
print("coordination required: ",coordination_required)

# Game B (Battle of the Sexes) and Game C (Stag Hunt) both have multiple equilibria
# and require coordination to avoid miscoordination (0, 0) or a suboptimal equilibrium (2, 2).
# Specifically, Game C (Stag Hunt) requires coordination to reach the unique Pareto-optimal outcome (S, S) = (3, 3).

# ---- (e) Why Nash Equilibrium need not be socially optimal -----------------
# TODO: write your explanation here as a comment, with reference to Game A.
#in game A both prisones benefit more if they both dont confess (i.e it is socially optimal to not confess)
# if both confess (acc to the equilibrium)  they get smaller payoffs than if both were to not confess 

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
    table_rows = []
    for name, (payoffs, rows, cols) in GAMES.items():
        game = []
        game.append(name)
        pure_equilibriums = pure_nash(payoffs)
    
        drow, dcol = dominant_strategies(payoffs)
        if drow is not None:
            drow = rows[drow]
        if dcol is not None:
            dcol = cols[dcol]
        game.append((drow,dcol))
        game.append(len(pure_equilibriums))
        if(name in coordination_required):game.append("YES")
        else: game.append("NO")

        if(len(pure_equilibriums)==0):game.append("No pure equilibirum")
        elif(drow!=None and dcol!=None):game.append("Dominant strategy exists")
        elif(name in coordination_required):game.append("Coordination required for best result")
        else :game.append("Unknown stratgey")
        table_rows.append(game)

    print(TABLE_COLUMNS)
    for i in range(len(table_rows)):
        print(table_rows[i])   
        
    






def main():
    for name, (payoffs, rows, cols) in GAMES.items():
        print(f"Game {name}")
        # TODO: print equilibria and dominant strategies
        equilibria = [(rows[r], cols[c]) for r, c in pure_nash(payoffs)]
        print("Pure nash equilibrium:", equilibria)
        drow = dominant_strategies(payoffs)[0]
        dcol = dominant_strategies(payoffs)[0]
        if(drow!=None):
            drow = rows[drow]
        if(dcol!=None):
            dcol = cols[dcol]
        print("dominant strategies:","(", drow,",", dcol,")")
    print("\n")
    print_comparison_table()


if __name__ == "__main__":
    main()