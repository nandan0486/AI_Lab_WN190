
# IMPLEMENTING UNIFICATION IN FIRST-ORDER LOGIC

# Check whether a term is a variable
def is_variable(term):
    return isinstance(term, str) and term[0].islower() and term not in ["john", "mary"]


# Apply substitutions to a term
def apply_substitution(term, theta):

    if isinstance(term, str):
        while term in theta:
            term = theta[term]
        return term

    if isinstance(term, tuple):
        return (term[0],) + tuple(
            apply_substitution(arg, theta) for arg in term[1:]
        )

    return term


# Occurs check
def occurs(variable, term, theta):

    term = apply_substitution(term, theta)

    if variable == term:
        return True

    if isinstance(term, tuple):
        return any(occurs(variable, arg, theta)
                   for arg in term[1:])

    return False


# Unification algorithm
def unify(x, y, theta):

    x = apply_substitution(x, theta)
    y = apply_substitution(y, theta)

    # If both expressions are identical
    if x == y:
        return theta

    # If x is a variable
    if is_variable(x):

        if occurs(x, y, theta):
            return None

        theta[x] = y
        return theta

    # If y is a variable
    if is_variable(y):

        if occurs(y, x, theta):
            return None

        theta[y] = x
        return theta

    # If both are compound terms or predicates
    if isinstance(x, tuple) and isinstance(y, tuple):

        # Check function/predicate name and arity
        if x[0] != y[0] or len(x) != len(y):
            return None

        # Unify corresponding arguments
        for a, b in zip(x[1:], y[1:]):

            theta = unify(a, b, theta)

            if theta is None:
                return None

        return theta

    # Different constants or incompatible expressions
    return None


# Display the MGU
def display_result(expr1, expr2):

    print("\nExpression 1:", expr1)
    print("Expression 2:", expr2)

    theta = unify(expr1, expr2, {})

    if theta is None:
        print("Expected Result: FAILURE")
        print("Unification is not possible.")
    else:
        print("MGU: θ =", theta)
        print("Result: Unification successful.")


# -----------------------------------
# TEST CASE 1
# -----------------------------------

print("\n========== TEST CASE 1 ==========")

# P(x, a) and P(b, y)
expr1 = ("P", "x", "a")
expr2 = ("P", "b", "y")

display_result(expr1, expr2)


# -----------------------------------
# TEST CASE 2
# -----------------------------------

print("\n========== TEST CASE 2 ==========")

# Knows(John, x) and Knows(y, Mary)
expr1 = ("Knows", "John", "x")
expr2 = ("Knows", "y", "Mary")

display_result(expr1, expr2)


# -----------------------------------
# TEST CASE 3
# -----------------------------------

print("\n========== TEST CASE 3 ==========")

# f(x, g(a)) and f(g(y), g(a))
expr1 = ("f", "x", ("g", "a"))
expr2 = ("f", ("g", "y"), ("g", "a"))

display_result(expr1, expr2)


# -----------------------------------
# TEST CASE 4
# -----------------------------------

print("\n========== TEST CASE 4 ==========")

# Loves(x, x) and Loves(John, Mary)
expr1 = ("Loves", "x", "x")
expr2 = ("Loves", "John", "Mary")

display_result(expr1, expr2)


# -----------------------------------
# TEST CASE 5
# -----------------------------------

print("\n========== TEST CASE 5 ==========")

# x and f(x)
expr1 = "x"
expr2 = ("f", "x")

display_result(expr1, expr2)
