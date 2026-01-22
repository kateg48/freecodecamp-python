# Shortest Path Algorithm Implementation

## Technical Specification

In this project, you'll learn how to use functions, loops, conditional statements, and dictionary comprehensions to implement a Shortest Path algorithm.

## Task Description

The task is to implement Dijkstra's algorithm (or a shortest path algorithm) to find the shortest path between nodes in a weighted graph. The implementation uses dictionary comprehensions for efficient data structure initialization and demonstrates core programming concepts.

### Requirements:
- Represent a graph as a dictionary where keys are nodes and values are lists of tuples (neighbor, weight)
- Find the shortest path from a starting node to a target node (or all nodes)
- Calculate the shortest distances from the start node to all reachable nodes
- Track the actual paths taken (sequence of nodes)
- Use dictionary comprehensions for initialization
- Display the distance and path for each target node
- Return both distances and paths dictionaries

### Example Usage:
- **Graph**: Nodes A-F with weighted edges
- **Start**: `'A'`, **Target**: `'F'`
- **Output**: 
  ```
  A-F distance: 9
  Path: A -> C -> B -> F
  ```

## Implementation Description

The implementation uses Dijkstra's algorithm to find shortest paths in a weighted graph:

### 1. **Graph Representation**
   ```python
   my_graph = {
       'A': [('B', 5), ('C', 3), ('E', 11)],
       'B': [('A', 5), ('C', 1), ('F', 2)],
       'C': [('A', 3), ('B', 1), ('D', 1), ('E', 5)],
       'D': [('C', 1), ('E', 9), ('F', 3)],
       'E': [('A', 11), ('C', 5), ('D', 9)],
       'F': [('B', 2), ('D', 3)]
   }
   ```
   - Dictionary where each key is a node
   - Values are lists of tuples: `(neighbor_node, edge_weight)`
   - Represents a weighted, undirected graph
   - Each edge appears twice (once for each direction)

### 2. **shortest_path(graph, start, target='')**
   This function implements the shortest path algorithm:

   **Parameters**:
   - `graph`: Dictionary representation of the graph
   - `start`: Starting node for path calculation
   - `target`: Target node (empty string means find paths to all nodes)

   **Initialization with Dictionary Comprehensions**:
   ```python
   unvisited = list(graph)
   distances = {node: 0 if node == start else float('inf') for node in graph}
   paths = {node: [] for node in graph}
   paths[start].append(start)
   ```
   - **`unvisited`**: List of all nodes that haven't been processed
   - **`distances`**: Dictionary comprehension initializing distances
     - Start node: distance = 0
     - All other nodes: distance = infinity (`float('inf')`)
   - **`paths`**: Dictionary comprehension initializing empty path lists
   - **`paths[start]`**: Initialize start node's path with itself

   **Main Algorithm Loop**:
   ```python
   while unvisited:
       current = min(unvisited, key=distances.get)
   ```
   - Continues until all nodes are visited
   - Selects the unvisited node with minimum distance
   - Uses `min()` with `key=distances.get` to find the node with smallest distance

   **Relaxation (Updating Neighbors)**:
   ```python
   for node, distance in graph[current]:
       if distance + distances[current] < distances[node]:
           distances[node] = distance + distances[current]
   ```
   - Iterates through all neighbors of the current node
   - For each neighbor, calculates new distance: `current_distance + edge_weight`
   - If new distance is shorter, updates the distance
   - This is the "relaxation" step of Dijkstra's algorithm

   **Path Tracking**:
   ```python
   if paths[node] and paths[node][-1] == node:
       paths[node] = paths[current][:]
   else:
       paths[node].extend(paths[current])
   paths[node].append(node)
   ```
   - Updates the path to each node when a shorter route is found
   - **Condition check**: If path already ends with the node (initial state)
     - Replace entire path with current node's path (using slice `[:]` for copy)
   - **Otherwise**: Extend current path with current node's path
   - Append the neighbor node to complete the path

   **Mark as Visited**:
   ```python
   unvisited.remove(current)
   ```
   - Removes current node from unvisited list
   - Ensures each node is processed exactly once

   **Output Results**:
   ```python
   targets_to_print = [target] if target else graph
   for node in targets_to_print:
       if node == start:
           continue
       print(f'\n{start}-{node} distance: {distances[node]}\nPath: {" -> ".join(paths[node])}')
   ```
   - Determines which nodes to display:
     - If `target` specified: only show that node
     - Otherwise: show all nodes
   - Skips the start node (distance is 0, path is trivial)
   - Prints formatted output with distance and path
   - Uses `" -> ".join()` to format the path nicely

   **Return**:
   ```python
   return distances, paths
   ```
   - Returns both distances and paths dictionaries
   - Allows further processing if needed

### 3. **Main Execution**
   ```python
   shortest_path(my_graph, 'A', 'F')
   ```
   - Calls the function with the example graph
   - Finds shortest path from 'A' to 'F'
   - Displays the result

### 4. **Algorithm Details (Dijkstra's Algorithm)**

   Dijkstra's algorithm works as follows:

   1. **Initialization**: 
      - Set distance to start node = 0
      - Set distance to all other nodes = infinity
      - Mark all nodes as unvisited

   2. **Main Loop**:
      - Select unvisited node with minimum distance
      - Mark it as visited (remove from unvisited)
      - For each neighbor:
        - Calculate new distance = current_distance + edge_weight
        - If new distance < existing distance:
          - Update distance
          - Update path

   3. **Termination**:
      - When all nodes are visited (or target reached)
      - Distances contain shortest paths from start

   **Example walkthrough** (finding path from 'A' to 'F'):
   - Initial: `distances = {'A': 0, 'B': inf, 'C': inf, 'D': inf, 'E': inf, 'F': inf}`
   - Visit A: Update neighbors B(5), C(3), E(11)
   - Visit C (min unvisited): Update neighbors B(1→4), D(1→4), E(5→8)
   - Visit B (min unvisited): Update neighbor F(2→6)
   - Visit D (min unvisited): Update neighbor F(3→7)
   - Visit F (min unvisited): Found target!
   - Final: A→F distance = 9, Path: A → C → B → F

### 5. **Key Features**

   - **Dictionary Comprehensions**: 
     - Efficient initialization of `distances` and `paths` dictionaries
     - Concise and Pythonic way to create dictionaries
     - Example: `{node: 0 if node == start else float('inf') for node in graph}`
   
   - **Dijkstra's Algorithm**:
     - Greedy algorithm that finds shortest paths
     - Works for graphs with non-negative edge weights
     - Guarantees optimal solution
   
   - **Path Tracking**:
     - Not only calculates distances but also tracks actual paths
     - Maintains sequence of nodes from start to each node
   
   - **Flexible Output**:
     - Can find path to specific target or all nodes
     - Formatted output with distances and paths
   
   - **Graph Representation**:
     - Clean dictionary-based representation
     - Easy to modify and extend

### 6. **Dictionary Comprehension Examples**

   **Distances Initialization**:
   ```python
   distances = {node: 0 if node == start else float('inf') for node in graph}
   ```
   - Creates dictionary with all graph nodes as keys
   - Start node gets value 0, others get infinity
   - Conditional expression in comprehension

   **Paths Initialization**:
   ```python
   paths = {node: [] for node in graph}
   ```
   - Creates dictionary with all graph nodes as keys
   - Each value is an empty list (will store path)
   - Simple comprehension without condition

### 7. **Usage Examples**

   ```python
   # Find shortest path from A to F
   distances, paths = shortest_path(my_graph, 'A', 'F')
   # Output: A-F distance: 9, Path: A -> C -> B -> F
   
   # Find shortest paths from A to all nodes
   distances, paths = shortest_path(my_graph, 'A')
   # Output: Shows distances and paths to B, C, D, E, F
   
   # Find shortest path from C to D
   distances, paths = shortest_path(my_graph, 'C', 'D')
   # Output: C-D distance: 1, Path: C -> D
   ```

### 8. **Algorithm Complexity**

   - **Time Complexity**: O(V²) where V is number of vertices
     - For each node: find minimum (O(V)) and update neighbors (O(E))
     - Can be improved to O((V+E)log V) with priority queue
   
   - **Space Complexity**: O(V)
     - Stores distances and paths for all nodes
     - Unvisited list

### 9. **Edge Cases Handled**

   - **Start node**: Correctly initializes with distance 0
   - **Unreachable nodes**: Remain at infinity distance
   - **Self-loops**: Handled correctly (distance 0 for start)
   - **Multiple paths**: Algorithm finds the shortest one
   - **Empty target**: Shows paths to all nodes

This implementation demonstrates the use of:
- **Variables**: Storing graph, distances, paths, and intermediate values
- **Functions**: Modular function design with parameters and return values
- **Loops**: `while` loop for algorithm iteration, `for` loop for neighbor processing
- **Conditional Statements**: `if` statements for distance updates and path tracking
- **Dictionary Comprehensions**: Efficient initialization of data structures
- **Dictionary Operations**: Accessing, updating, and iterating over dictionaries
- **List Operations**: Appending, extending, slicing, and joining
- **Graph Algorithms**: Implementation of Dijkstra's shortest path algorithm
- **Data Structures**: Using dictionaries and lists for graph representation
- **String Formatting**: F-strings and join operations for output
- **Algorithm Design**: Greedy algorithm implementation
