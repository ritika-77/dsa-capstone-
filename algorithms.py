from collections import deque

def bfs_shortest_path(graph, start, goal):

    visited = set()
    queue = deque([[start]])

    if start == goal:
        return [start]

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node not in visited:
            neighbours = graph[node]

            for neighbour in neighbours:
                new_path = list(path)
                new_path.append(neighbour)
                queue.append(new_path)

                if neighbour == goal:
                    return new_path

            visited.add(node)

    return []

def dfs_depth(graph, start, depth, visited=None):

    if visited is None:
        visited = set()

    if depth < 0:
        return visited

    visited.add(start)

    for neighbour in graph[start]:
        if neighbour not in visited:
            dfs_depth(graph, neighbour, depth - 1, visited)

    return visited