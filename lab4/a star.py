import heapq

def a_star(graph, heuristic, start, goal):

    if start not in graph:
        print("Invalid start node")
        return

    if goal not in graph:
        print("Goal node does not exist")
        return

    open_list = []

    g = {node: float('inf') for node in graph}
    g[start] = 0

    parent = {start: None}

    heapq.heappush(open_list, (heuristic[start], start))

    while open_list:

        f_value, current = heapq.heappop(open_list)

        if f_value != g[current] + heuristic[current]:
            continue

        if current == goal:

            path = []
            temp = current

            while temp is not None:
                path.append(temp)
                temp = parent[temp]

            path.reverse()

            print("Optimal Path:", " -> ".join(path))
            print("Total Cost:", g[goal])
            return

        for neighbour, cost in graph[current].items():

            tentative_g = g[current] + cost

            if tentative_g < g[neighbour]:

                g[neighbour] = tentative_g
                parent[neighbour] = current

                f = g[neighbour] + heuristic[neighbour]

                heapq.heappush(open_list, (f, neighbour))

    print("No path exists")


# Base Graph

graph = {
    'A': {'B': 1, 'C': 2, 'H': 7},
    'B': {'D': 4, 'E': 6},
    'C': {'F': 3, 'G': 2},
    'D': {'E': 7},
    'E': {},
    'F': {'H': 1},
    'G': {'H': 2},
    'H': {}
}

heuristic = {
    'A': 5,
    'B': 3,
    'C': 4,
    'D': 2,
    'E': 6,
    'F': 3,
    'G': 1,
    'H': 0
}


# Test Case 1

print("\nTEST CASE 1")
print("Input: Start = A, Goal = H")
a_star(graph, heuristic, 'A', 'H')


# Test Case 2

print("\nTEST CASE 2")
print("Input: Start = A, Goal = A")
a_star(graph, heuristic, 'A', 'A')


# Test Case 3

print("\nTEST CASE 3")
print("Input: Start = A, Goal = D")
a_star(graph, heuristic, 'A', 'D')


# Test Case 4

print("\nTEST CASE 4")
print("Input: Start = A, Goal = F")
a_star(graph, heuristic, 'A', 'F')


# Test Case 5

print("\nTEST CASE 5")
print("Input: Start = A, Goal = Z")
a_star(graph, heuristic, 'A', 'Z')


# Test Case 6

print("\nTEST CASE 6")

graph6 = {
    'A': {'B': 2},
    'B': {'A': 2},
    'C': {}
}

heuristic6 = {
    'A': 2,
    'B': 1,
    'C': 0
}

print("Input: Start = A, Goal = C")
a_star(graph6, heuristic6, 'A', 'C')


# Test Case 7

print("\nTEST CASE 7")
print("Input: Start = A, Goal = H")
a_star(graph, heuristic, 'A', 'H')


# Test Case 8

print("\nTEST CASE 8")
print("Input: Start = X, Goal = H")
a_star(graph, heuristic, 'X', 'H')


print("\nALL TEST CASES EXECUTED SUCCESSFULLY")