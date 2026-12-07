"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # EDGE CASE: the start node is not in the graph (or graph is empty).
    # return an empty list instead of raising a KeyError so callers
    # can handle "nothing to traverse" gracefully.
    if start not in graph:
        return []

    # A queue (FIFO) is used because BFS must visit nodes in the exact
    # order they are discovered.  The oldest discovered node is processed
    # first, which is what produces the level-by-level behavior.
    # A stack (LIFO) would instead produce depth-first behavior.
    queue = deque([start])

    # visited prevents infinite loops on cyclic graphs and prevents
    # the same node from being enqueued twice (which would also waste
    # memory and distort the output order).
    visited = {start}

    # order records the sequence in which nodes are dequeued/visited.
    order = []

    while queue:
        # Pop from the FRONT — this is the "breadth" guarantee.
        node = queue.popleft()
        order.append(node)

        # Neighbors are appended to the BACK of the queue.  They will not
        # be processed until every node already in the queue (i.e., every
        # node at the current level and earlier levels) has been handled.
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)   # Mark on ENQUEUE, not on dequeue,
                queue.append(neighbor)  # to avoid duplicate queue entries.

    # BFS vs DFS: BFS uses a queue and expands uniformly outward in rings
    # of increasing distance; DFS uses a stack/recursion and dives as deep
    # as possible before backtracking.  BFS finds shortest paths in
    # unweighted graphs; DFS is better for cycle detection, topological
    # sorting, and exhaustive path enumeration.
    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # Real-world example: a small streaming-platform recommendation network.
    # Nodes = content titles.  Edges = "users who watched one also watched
    # the other" (a co-view similarity link).
    graph = {
        "SciFi_Saga":     ["Space_Opera", "AI_Thriller"],
        "Space_Opera":    ["SciFi_Saga", "AI_Thriller", "Alien_World"],
        "AI_Thriller":    ["SciFi_Saga", "Space_Opera", "Mystery_Noir"],
        "Alien_World":    ["Space_Opera", "Documentary_Space"],
        "Mystery_Noir":   ["AI_Thriller", "Crime_Drama"],
        "Documentary_Space": ["Alien_World"],
        "Crime_Drama":    ["Mystery_Noir"],
    }

    print("\n=== GRAPH STRUCTURE ===")
    print("Adjacency list (content title -> co-viewed titles):")
    for node, neighbors in graph.items():
        print(f"  {node:>18} -> {', '.join(neighbors)}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    start = "SciFi_Saga"
    print(f"Start node: {start}")
    result = bfs(graph, start)
    print(f"BFS visit order: {result}")

    # Explanation of level-by-level visiting:
    # Level 0: SciFi_Saga
    # Level 1: Space_Opera, AI_Thriller
    # Level 2: Alien_World, Mystery_Noir
    # Level 3: Documentary_Space, Crime_Drama
    # Each level is fully dequeued before the next level begins because
    # new neighbors always go to the back of the FIFO queue.
    print("Levels: "
          "[SciFi_Saga] -> [Space_Opera, AI_Thriller] -> "
          "[Alien_World, Mystery_Noir] -> [Documentary_Space, Crime_Drama]")

    # Add a new node and edge, then re-run BFS to show the updated order.
    graph["Comedy_Relief"] = ["SciFi_Saga"]
    graph["SciFi_Saga"].append("Comedy_Relief")
    print("\nAfter adding node 'Comedy_Relief' connected to 'SciFi_Saga':")
    print(f"Updated BFS visit order: {bfs(graph, start)}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge case 1: start node not present in the graph.
    # The guard clause returns [] rather than throwing KeyError.
    print("1) Missing start node 'Nonexistent':",
          bfs(graph, "Nonexistent"))

    # Edge case 2: empty graph.
    print("2) Empty graph:", bfs({}, "Anything"))

    # Edge case 3: single-node graph (no edges).
    print("3) Single-node graph:", bfs({"Solo": []}, "Solo"))

    # Edge case 4: disconnected graph — BFS only reaches the component
    # containing the start node; other components are unreachable.
    disconnected = {
        "A": ["B"],
        "B": ["A"],
        "C": ["D"],   # separate component
        "D": ["C"],
    }
    print("4) Disconnected graph from 'A':", bfs(disconnected, "A"),
          "(note: 'C' and 'D' are unreachable)")

    # Edge case 5: starting from a different node changes the order
    # but the algorithm still behaves correctly.
    print("5) Same graph, start at 'Alien_World':",
          bfs(graph, "Alien_World"))


if __name__ == "__main__":
    main()