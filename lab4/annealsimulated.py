import math
import random

# Objective function
def objective(x):
    return (x - 3) ** 2


# Generate neighbouring state
def generate_neighbour(current_state):
    return current_state + random.uniform(-1, 1)


# Simulated Annealing Algorithm
def simulated_annealing(initial_state, initial_temperature,
                        cooling_rate, minimum_temperature,
                        maximum_iterations, seed):

    random.seed(seed)

    current_state = initial_state
    current_cost = objective(current_state)

    best_state = current_state
    best_cost = current_cost

    temperature = initial_temperature

    for iteration in range(maximum_iterations):

        if temperature <= minimum_temperature:
            break

        # Generate candidate state
        candidate_state = generate_neighbour(current_state)
        candidate_cost = objective(candidate_state)

        # Calculate change in cost
        delta = candidate_cost - current_cost

        # Accept or reject candidate
        if delta < 0:
            accept = True
        else:
            probability = math.exp(-delta / temperature)
            accept = random.random() < probability

        if accept:
            current_state = candidate_state
            current_cost = candidate_cost

            # Update best state
            if current_cost < best_cost:
                best_state = current_state
                best_cost = current_cost

        # Reduce temperature
        temperature = temperature * cooling_rate

    print("Best State (x):", f"{best_state:.6f}")
    print("Minimum Function Value:", f"{best_cost:.8f}")


# ------------------------------------------------
# TEST CASE 1 - Initial State at the Optimum
# ------------------------------------------------

print("\nTEST CASE 1 - Initial State at the Optimum")

print("Input: Initial State = 3")
simulated_annealing(3, 100, 0.95, 0.01, 500, 1)


# ------------------------------------------------
# TEST CASE 2 - Initial State Below the Optimum
# ------------------------------------------------

print("\nTEST CASE 2 - Initial State Below the Optimum")

print("Input: Initial State = -5")
simulated_annealing(-5, 100, 0.95, 0.01, 500, 42)


# ------------------------------------------------
# TEST CASE 3 - Initial State Above the Optimum
# ------------------------------------------------

print("\nTEST CASE 3 - Initial State Above the Optimum")

print("Input: Initial State = 9")
simulated_annealing(9, 100, 0.95, 0.01, 500, 7)


# ------------------------------------------------
# TEST CASE 4 - Low Initial Temperature
# ------------------------------------------------

print("\nTEST CASE 4 - Low Initial Temperature")

print("Input: Initial State = 0")
simulated_annealing(0, 1, 0.9, 0.01, 500, 10)


# ------------------------------------------------
# TEST CASE 5 - Fast Cooling Schedule
# ------------------------------------------------

print("\nTEST CASE 5 - Fast Cooling Schedule")

print("Input: Initial State = 10")
simulated_annealing(10, 100, 0.5, 0.01, 100, 21)


print("\nALL TEST CASES EXECUTED SUCCESSFULLY")