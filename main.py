import math
import matplotlib.pyplot as plt

# -------------------------------
# Step 1: Define cities and flight cost matrix
# -------------------------------
cities = ["Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata", "Hyderabad"]
n = len(cities)

# -1 = no direct flight
graph = [
    [0, 3, 8, -1, -4, -1],   # Delhi
    [-1, 0, 2, 5, -1, -1],   # Mumbai
    [-1, -1, 0, -3, -1, 4],  # Bangalore
    [-1, -1, -1, 0, 2, 6],   # Chennai
    [-1, -1, -1, -1, 0, 1],  # Kolkata
    [-1, -2, -1, -1, -1, 0]  # Hyderabad
]

# Replace -1 with infinity for easier calculations
for i in range(n):
    for j in range(n):
        if graph[i][j] == -1 and i != j:
            graph[i][j] = math.inf


# -------------------------------
# Step 2: Dijkstra Algorithm
# -------------------------------
def dijkstra(src):
    dist = [math.inf] * n
    visited = [False] * n
    parent = [-1] * n
    dist[src] = 0

    for _ in range(n):
        # Pick the unvisited node with smallest distance
        u = -1
        for i in range(n):
            if not visited[i] and (u == -1 or dist[i] < dist[u]):
                u = i

        visited[u] = True
        for v in range(n):
            if not visited[v] and graph[u][v] != math.inf:
                if dist[v] > dist[u] + graph[u][v]:
                    dist[v] = dist[u] + graph[u][v]
                    parent[v] = u
    return dist, parent


# -------------------------------
# Step 3: Bellman-Ford Algorithm
# -------------------------------
def bellman_ford(src):
    dist = [math.inf] * n
    parent = [-1] * n
    dist[src] = 0

    for _ in range(n - 1):
        for u in range(n):
            for v in range(n):
                if graph[u][v] != math.inf and dist[u] + graph[u][v] < dist[v]:
                    dist[v] = dist[u] + graph[u][v]
                    parent[v] = u

    # Negative cycle check
    for u in range(n):
        for v in range(n):
            if graph[u][v] != math.inf and dist[u] + graph[u][v] < dist[v]:
                print("⚠️ Negative cycle detected!")
                return None, None

    return dist, parent


# -------------------------------
# Step 4: Floyd-Warshall Algorithm
# -------------------------------
def floyd_warshall():
    dist = [row[:] for row in graph]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


# -------------------------------
# Step 5: Draw Graph with matplotlib
# -------------------------------
def draw_graph(title, highlight_edges=None):
    plt.figure(figsize=(8, 6))
    plt.title(title, fontsize=14, weight='bold')

    # Positions for each city
    pos = {
        "Delhi": (0, 3),
        "Mumbai": (2, 4),
        "Bangalore": (4, 3),
        "Chennai": (4, 1),
        "Kolkata": (2, 0),
        "Hyderabad": (0, 1)
    }

    # Draw nodes
    for city, (x, y) in pos.items():
        plt.scatter(x, y, s=1200, color='lightblue', edgecolor='black', zorder=2)
        plt.text(x, y, city, fontsize=12, ha='center', va='center', weight='bold')

    # Draw edges
    for i in range(n):
        for j in range(n):
            if graph[i][j] != math.inf and i != j:
                x1, y1 = pos[cities[i]]
                x2, y2 = pos[cities[j]]
                color = 'gray'
                lw = 1
                if highlight_edges and (cities[i], cities[j]) in highlight_edges:
                    color = 'red'
                    lw = 2.5
                plt.arrow(x1, y1, (x2 - x1) * 0.85, (y2 - y1) * 0.85,
                          head_width=0.1, length_includes_head=True, color=color, lw=lw, alpha=0.7)
                # Weight label
                midx, midy = (x1 + x2) / 2, (y1 + y2) / 2
                plt.text(midx, midy, str(graph[i][j]), fontsize=10, color='blue')

    plt.axis('off')
    plt.show()


# -------------------------------
# Step 6: Display Graph Matrix
# -------------------------------
print("\n✈️ Flight Cost Matrix (INF = No direct flight):")
print("       ", end="")
for c in cities:
    print(f"{c[:6]:>10}", end="")
print()
for i, c in enumerate(cities):
    print(f"{c[:6]:>6}", end="  ")
    for val in graph[i]:
        print(f"{val if val != math.inf else 'INF':>10}", end="")
    print()

# -------------------------------
# Step 7: Run Algorithms and Display Results
# -------------------------------
src = 0  # Delhi
draw_graph("Flight Network - All Cities & Routes")

# --- Dijkstra ---
print("\n--- Dijkstra’s Shortest Path (from Delhi) ---")
dijkstra_dist, dijkstra_parent = dijkstra(src)
for i in range(n):
    print(f"Delhi → {cities[i]} = {dijkstra_dist[i]}")

# Highlight Dijkstra paths
highlight_edges = []
for i in range(n):
    if dijkstra_parent[i] != -1:
        highlight_edges.append((cities[dijkstra_parent[i]], cities[i]))
draw_graph("Dijkstra Shortest Paths (Delhi as Source)", highlight_edges)

# --- Bellman-Ford ---
print("\n--- Bellman-Ford Shortest Path (from Delhi) ---")
bellman_dist, bellman_parent = bellman_ford(src)
if bellman_dist:
    for i in range(n):
        print(f"Delhi → {cities[i]} = {bellman_dist[i]}")
    highlight_edges = []
    for i in range(n):
        if bellman_parent[i] != -1:
            highlight_edges.append((cities[bellman_parent[i]], cities[i]))
    draw_graph("Bellman-Ford Shortest Paths (Delhi as Source)", highlight_edges)

# --- Floyd-Warshall ---
print("\n--- Floyd-Warshall (All-Pairs Shortest Paths) ---")
fw_dist = floyd_warshall()
for i in range(n):
    for j in range(n):
        print(f"{cities[i]} → {cities[j]} = {fw_dist[i][j]}")
    print()

draw_graph("Floyd-Warshall All-Pairs Shortest Paths")

print("\n✅ Summary:")
print("• Dijkstra: Fastest but no negative edges.")
print("• Bellman-Ford: Handles negative edges, detects cycles.")
print("• Floyd-Warshall: Finds all-pairs shortest paths (slower).")
