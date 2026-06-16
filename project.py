import heapq

# ==========================================
# Intelligent Campus Navigation Assistant
# Using A* Search Algorithm
# ==========================================

campus = {

    "Library": {
        "Cafeteria": (2, 5),
        "Computer Lab": (4, 8)
    },

    "Cafeteria": {
        "Library": (2, 5),
        "Admin Office": (3, 4),
        "Parking Area": (6, 10)
    },

    "Computer Lab": {
        "Library": (4, 8),
        "Admin Office": (5, 7),
        "Classroom Block": (3, 4)
    },

    "Admin Office": {
        "Cafeteria": (3, 4),
        "Computer Lab": (5, 7),
        "Auditorium": (4, 5)
    },

    "Parking Area": {
        "Cafeteria": (6, 10),
        "Auditorium": (3, 4)
    },

    "Classroom Block": {
        "Computer Lab": (3, 4),
        "Auditorium": (2, 2)
    },

    "Auditorium": {
        "Admin Office": (4, 5),
        "Parking Area": (3, 4),
        "Classroom Block": (2, 2)
    }
}

# ------------------------------------------
# CO3 : Constraint Satisfaction
# ------------------------------------------

blocked_paths = [
    ("Parking Area", "Auditorium")
]

# ------------------------------------------
# CO5 : Probabilistic Reasoning
# ------------------------------------------

traffic_probability = {

    "Library": 0.2,
    "Cafeteria": 0.9,
    "Computer Lab": 0.4,
    "Admin Office": 0.3,
    "Parking Area": 0.7,
    "Classroom Block": 0.2,
    "Auditorium": 0.1
}

# ------------------------------------------
# Heuristic Values
# Estimated distance to Auditorium
# ------------------------------------------

heuristic = {

    "Library": 8,
    "Cafeteria": 6,
    "Computer Lab": 4,
    "Admin Office": 3,
    "Parking Area": 5,
    "Classroom Block": 2,
    "Auditorium": 0
}

# ------------------------------------------
# Input Formatting
# ------------------------------------------

def normalize_location(user_input):
    return user_input.strip().title()

# ------------------------------------------
# CO2 : A* Search Algorithm
# ------------------------------------------

def a_star_navigation(graph, start, goal, mode):

    open_list = []

    heapq.heappush(
        open_list,
        (heuristic[start], 0, start, [])
    )

    visited = set()

    while open_list:

        f_cost, g_cost, node, path = heapq.heappop(open_list)

        if node in visited:
            continue

        visited.add(node)

        path = path + [node]

        if node == goal:
            return g_cost, path

        for neighbor, values in graph[node].items():

            if ((node, neighbor) in blocked_paths or
                (neighbor, node) in blocked_paths):
                continue

            distance = values[0]
            time = values[1]

            if mode == "shortest":

                new_g = g_cost + distance

            elif mode == "fastest":

                new_g = g_cost + time

            elif mode == "safest":

                safety_penalty = (
                    traffic_probability[neighbor] * 10
                )

                new_g = (
                    g_cost +
                    distance +
                    safety_penalty
                )

            new_f = new_g + heuristic[neighbor]

            heapq.heappush(
                open_list,
                (new_f, new_g, neighbor, path)
            )

    return float("inf"), []

# ------------------------------------------
# Main Program
# ------------------------------------------

print("==========================================")
print(" Intelligent Campus Navigation Assistant ")
print("         Using A* Search")
print("==========================================")

print("\nAvailable Locations:\n")

for place in campus:
    print("-", place)

source = normalize_location(
    input("\nEnter Starting Location: ")
)

destination = normalize_location(
    input("Enter Destination Location: ")
)

if source not in campus:
    print("\nInvalid Starting Location")
    exit()

if destination not in campus:
    print("\nInvalid Destination Location")
    exit()

print("\nSelect Route Preference")
print("1. Shortest Route")
print("2. Fastest Route")
print("3. Safest Route")

choice = input("\nEnter Your Choice: ").strip()

if choice == "1":
    mode = "shortest"

elif choice == "2":
    mode = "fastest"

elif choice == "3":
    mode = "safest"

else:
    print("\nInvalid Choice")
    exit()

cost, route = a_star_navigation(
    campus,
    source,
    destination,
    mode
)

print("\n===================================")
print("        Navigation Result")
print("===================================")

if cost == float("inf"):

    print("\nNo Route Found")

else:

    print("\nSelected Mode :", mode.upper())

    print("\nBest Route :")
    print(" -> ".join(route))

    if mode == "shortest":
        print("\nTotal Distance :", cost)

    elif mode == "fastest":
        print("\nTotal Time :", cost, "minutes")

    elif mode == "safest":
        print("\nSafety Score :", round(cost, 2))

print("\nSearch Algorithm Used : A* Search")