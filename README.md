# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

* Represent graphs using adjacency lists
* Implement BFS
* Use queues in graph traversal
* Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.



## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.



Reflection:

I learned how a queue's FIFO discipline is the mechanism that produces

BFS's ring-by-ring expansion, and how marking nodes visited at enqueue

time prevents redundant work. The main challenge was

reasoning about cycles and disconnected components without breaking the

traversal, however, I overcame it by testing incrementally with tiny graphs

before scaling up. Conceptually, BFS and DFS differ in their frontier

container: BFS uses a queue and explores consistently outward, which makes

it ideal for shortest-path and "closest neighbors first" problems

such as GPS routing or friend-of-friend suggestions. DFS uses a stack or

recursion and dives deep, which suits cycle detection, topological

sorting, and exhaustive path search which, most of the time, is commonly known as puzzle solving.

