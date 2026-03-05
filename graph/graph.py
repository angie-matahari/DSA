from collections import deque

class Node:

    def __init__(self, val, adjacency):
        pass

class Graph:
    def __init__(self, vertices):
        self.vertices = vertices  # Number of vertices
        self.adjacencyList = [[] for _ in range(vertices)]  # Adjacency list

    # Method to add an edge to the graph
    def addEdge(self, source, destination):
        self.adjacencyList[source].append(destination)
        self.adjacencyList[destination].append(source)  # For an undirected graph

    def dfs_iterative(self, vertex):
        if vertex is None:
            return
        visited = []
        stack = []

        stack.append(vertex)
        while stack:
            current = stack.pop()

            if current not in visited:
                print(current, end=" ")
                visited.append(current)

            for neighbour in self.adjacencyList[current]:
                if neighbour not in visited:
                    stack.append(neighbour)

    def dfs_recursive(self, vertex, visited):
        if vertex is None:
            return
        if vertex not in visited:
            visited.append(vertex)
            print(vertex, end=" ")
        for neighbour in self.adjacencyList[vertex]:
            if neighbour not in visited:
                self.dfs_recursive(neighbour, visited)

    def bfs(self, vertex):
        visited = []
        queue = deque()
        if vertex is None:
            return
        queue.append(vertex)
        while queue:
            current = queue.popleft()
            if current not in visited:
                visited.append(current)
                print(current, end=" ")
            for neighbour in self.adjacencyList[current]:
                if neighbour not in visited:
                    queue.append(neighbour)

class Solution1:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        if rooms is None:
            return
        visited = [False] * len(rooms)
        visited[0] = True
        stack = []
        stack.append(0)

        while stack:
            current = stack.pop()
            # if not visited[current]:
            #     visited[current] = True
            for key in rooms[current]:
                if not visited[key]:
                    visited[key] = True
                    stack.append(key)
        return all(visited)


if __name__ == "__main__":
    g = Graph(5)

    g.addEdge(0, 1)
    g.addEdge(0, 2)
    g.addEdge(0, 3)
    g.addEdge(1, 2)
    g.addEdge(2, 4)

    print(f"********** g.vertices {g.vertices}")
    print(f"****************** adjacencyList {g.adjacencyList}")

    print("dfs recursive")
    g.dfs_recursive(0, [])
    print("dfs iterative")
    g.dfs_iterative(0)
    print("bfs")
    g.bfs(0)
