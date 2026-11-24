
from itertools import combinations


# -----------------------------------------
# RESOLUTION FUNCTION
# -----------------------------------------

def resolve(c1, c2):

    resolvents = set()

    for literal in c1:

        # Find complementary literal
        complement = literal[1:] if literal.startswith("~") else "~" + literal

        if complement in c2:

            # Remove complementary literals
            new_clause = (c1 - {literal}) | (c2 - {complement})

            # Check whether clause is a tautology
            tautology = False

            for item in new_clause:
                opposite = item[1:] if item.startswith("~") else "~" + item

                if opposite in new_clause:
                    tautology = True
                    break

            if not tautology:
                resolvents.add(frozenset(new_clause))

    return resolvents


# -----------------------------------------
# RESOLUTION PROOF FUNCTION
# -----------------------------------------

def resolution_prove(kb, negated_query):

    # Convert clauses into sets
    clauses = set(frozenset(clause) for clause in kb)

    # Add negated query clauses
    for clause in negated_query:
        clauses.add(frozenset(clause))

    print("\nInitial Clauses:")

    for clause in clauses:
        print(clause if clause else "□")

    print("\nApplying Resolution:")

    while True:

        new_clauses = set()

        # Select every pair of clauses
        for c1, c2 in combinations(clauses, 2):

            resolvents = resolve(c1, c2)

            for resolvent in resolvents:

                print(c1, "AND", c2, "=>",
                      resolvent if resolvent else "□")

                # Empty clause found
                if len(resolvent) == 0:
                    print("\nPROVED")
                    print("Empty clause derived (□).")
                    return True

                if resolvent not in clauses:
                    new_clauses.add(resolvent)

        # No new clauses generated
        if not new_clauses:
            print("\nNOT PROVED")
            print("No more resolvents can be generated.")
            return False

        clauses.update(new_clauses)


# -----------------------------------------
# TEST CASES
# -----------------------------------------

# Test Case 1: Direct Fact
print("\n========== TEST CASE 1 ==========")

kb1 = [
    {"P"}
]

query1 = [
    {"~P"}
]

resolution_prove(kb1, query1)


# Test Case 2: One Implication
print("\n========== TEST CASE 2 ==========")

kb2 = [
    {"~P", "Q"},
    {"P"}
]

query2 = [
    {"~Q"}
]

resolution_prove(kb2, query2)


# Test Case 3: Chain of Implications
print("\n========== TEST CASE 3 ==========")

kb3 = [
    {"~P", "Q"},
    {"~Q", "R"},
    {"P"}
]

query3 = [
    {"~R"}
]

resolution_prove(kb3, query3)


# Test Case 4: Disjunctive Knowledge
print("\n========== TEST CASE 4 ==========")

kb4 = [
    {"P", "Q"},
    {"~P"}
]

query4 = [
    {"~Q"}
]

resolution_prove(kb4, query4)


# Test Case 5: Query Not Entailed
print("\n========== TEST CASE 5 ==========")

kb5 = [
    {"~P", "Q"}
]

query5 = [
    {"~P"}
]

resolution_prove(kb5, query5)


# -----------------------------------------
# ORIGINAL EXAMPLE
# -----------------------------------------

# R -> W
# W -> G
# R
# Query: G

print("\n========== ORIGINAL EXAMPLE ==========")

kb6 = [
    {"~R", "W"},
    {"~W", "G"},
    {"R"}
]

query6 = [
    {"~G"}
]

resolution_prove(kb6, query6)
