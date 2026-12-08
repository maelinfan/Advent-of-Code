"""
Brainstorming:

This is an adjacency list --> working with graphs.
    - Index through each line of input and create a vertex with adjacency list
    - How do I find the middle vertex? What is/are unique characteristic(s) only the middle one has?
        - Vertex is in the middle if eccentricity = graph radius
            - Find the eccentricity by running BFS from your vertex and 
            taking the max distance to any reachable vertex
            - Find the graph radius by taking the smallest eccentricity of all vertexes
                - So just find the eccentricity of all vertexes, and then look at the vertexes
                with the smallest eccentricity
"""
from collections import defaultdict
from collections import deque

# Answer to part 1
def parse(text):
    graph = defaultdict(set)
    for line in text.splitlines():
        left, right = line.split("-")
        source = int(left)
        for piece in right.split(","):
            neighbor = int(piece)
            graph[source].add(neighbor)
            graph[neighbor].add(source)
    return graph

with open("2026/day6_input.txt") as f:
    graph = parse(f.read())

def bfs(graph, start):
    dist = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    return dist

def find_center(graph):
    ecc = {node: max(bfs(graph, node).values()) for node in graph}
    return min(ecc, key=lambda node: ecc[node])

# Answer to part 2
def find_light(graph, target, anchors):
    a_dists = {light: bfs(graph, light) for light in anchors}
    matches = []

    for x in range(100):
        for y in range(100):
            if all(
                abs(x - ax) + abs(y - ay) == a_dists[light][target] 
                for light, (ax, ay) in anchors.items()
            ):
                matches.append((x, y))
    return matches

anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

print("Part 1:", find_center(graph))

def locate_2026(graph, anchors):
    known = dict(anchors)
    candidates = find_light(graph, 2026, known)

    for light in graph:
        if len(candidates) == 1:
            break
        spots = find_light(graph, light, known)
        if len(spots) == 1:  # we know exactly where this light is
            known[light] = spots[0]
            dist = bfs(graph, light)
            candidates = [
                (x, y) for x, y in candidates
                if abs(x - spots[0][0]) + abs(y - spots[0][1]) == dist[2026]
            ]

    return candidates

print("Part 2:", locate_2026(graph, anchors))