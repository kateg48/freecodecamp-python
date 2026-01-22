# Binary Search Tree Implementation

## Technical Specification

A Binary Search Tree (BST) is an common data structure where data is sorted hierarchically.

In this project, you'll learn how to construct your own BST and perform an in-order traversal. You'll also learn key operations like insertion, search, and deletion.

## Task Description

The task is to implement a Binary Search Tree (BST) data structure with core operations. A BST is a tree-based data structure where each node has at most two children, and the tree maintains the property that for any node, all values in its left subtree are smaller and all values in its right subtree are larger.

### Requirements:
- Implement a `TreeNode` class to represent individual nodes
- Implement a `BinarySearchTree` class with:
  - Insert operation to add new nodes while maintaining BST property
  - Search operation to find nodes by key
  - Delete operation to remove nodes while maintaining BST property
  - In-order traversal to visit nodes in sorted order
- Use recursive helper methods for tree operations
- Maintain the BST property: left < node < right
- Handle edge cases (empty tree, leaf nodes, nodes with one child)

### Example Usage:
- **Insert**: `[50, 30, 20, 40, 70, 60, 80]`
- **Search**: Find node with key 80
- **In-order traversal**: `[20, 30, 40, 50, 60, 70, 80]` (sorted order)
- **Delete**: Remove node 40
- **After deletion**: In-order traversal shows 40 is removed

## Implementation Description

The implementation consists of two classes that work together to create a functional Binary Search Tree:

### 1. **TreeNode Class**
   ```python
   class TreeNode:
       def __init__(self, key):
           self.key = key
           self.left = None
           self.right = None
   ```
   Represents a single node in the BST:

   - **`key`**: The value stored in the node
   - **`left`**: Reference to left child node (smaller values)
   - **`right`**: Reference to right child node (larger values)
   - **`__str__`**: String representation returns the key value

### 2. **BinarySearchTree Class**

   **Initialization**:
   ```python
   def __init__(self):
       self.root = None
   ```
   - Creates an empty BST with no root node
   - Root is `None` initially

   **Insert Operation**:
   ```python
   def _insert(self, node, key):
       if node is None:
           return TreeNode(key)
       if key < node.key:
           node.left = self._insert(node.left, key)
       elif key > node.key:
           node.right = self._insert(node.right, key)
       return node
   ```
   - **Recursive helper method** for insertion
   - **Base case**: If node is `None`, create and return new `TreeNode`
   - **Recursive case**: 
     - If `key < node.key`: Insert into left subtree
     - If `key > node.key`: Insert into right subtree
     - If `key == node.key`: No insertion (duplicate handling)
   - Returns the (possibly updated) node

   ```python
   def insert(self, key):
       self.root = self._insert(self.root, key)
   ```
   - **Public method** that starts insertion from root
   - Updates root if tree was empty

   **Search Operation**:
   ```python
   def _search(self, node, key):
       if node is None or node.key == key:
           return node
       if key < node.key:
           return self._search(node.left, key)
       return self._search(node.right, key)
   ```
   - **Recursive helper method** for searching
   - **Base cases**: 
     - Node is `None`: Key not found, return `None`
     - `node.key == key`: Found! Return the node
   - **Recursive cases**:
     - If `key < node.key`: Search left subtree
     - If `key > node.key`: Search right subtree
   - Returns the node if found, `None` otherwise

   ```python
   def search(self, key):
       return self._search(self.root, key)
   ```
   - **Public method** that starts search from root

   **Delete Operation**:
   ```python
   def _delete(self, node, key):
       if node is None:
           return node
       if key < node.key:
           node.left = self._delete(node.left, key)
       elif key > node.key:
           node.right = self._delete(node.right, key)
       else:
           # Node to delete found
           if node.left is None:
               return node.right
           elif node.right is None:
               return node.left
           
           # Node has two children
           node.key = self._min_value(node.right)
           node.right = self._delete(node.right, node.key)
       
       return node
   ```
   - **Recursive helper method** for deletion
   - **Base case**: If node is `None`, return `None` (key not found)
   - **Search phase**: Recursively find the node to delete
   - **Deletion phase** (when `key == node.key`):
     - **Case 1**: No left child → Replace with right child
     - **Case 2**: No right child → Replace with left child
     - **Case 3**: Two children → Replace with inorder successor (minimum in right subtree)
       - Find minimum value in right subtree
       - Copy that value to current node
       - Delete the minimum node from right subtree
   - Returns the (possibly updated) node

   ```python
   def delete(self, key):
       self.root = self._delete(self.root, key)
   ```
   - **Public method** that starts deletion from root

   **Helper Method - Find Minimum**:
   ```python
   def _min_value(self, node):
       while node.left is not None:
           node = node.left
       return node.key
   ```
   - Finds the minimum value in a subtree
   - In BST, minimum is always the leftmost node
   - Used during deletion when node has two children

   **In-order Traversal**:
   ```python
   def _inorder_traversal(self, node, result):
       if node:
           self._inorder_traversal(node.left, result)
           result.append(node.key)
           self._inorder_traversal(node.right, result)
   ```
   - **Recursive helper method** for in-order traversal
   - **Traversal order**: Left → Root → Right
   - Visits nodes in sorted (ascending) order
   - Appends each node's key to the result list

   ```python
   def inorder_traversal(self):
       result = []
       self._inorder_traversal(self.root, result)
       return result
   ```
   - **Public method** that performs in-order traversal
   - Returns a list of keys in sorted order

### 3. **Main Execution**
   ```python
   bst = BinarySearchTree()
   nodes = [50, 30, 20, 40, 70, 60, 80]
   
   for node in nodes:
       bst.insert(node)
   
   print('Search for 80:', bst.search(80))
   print("Inorder traversal:", bst.inorder_traversal())
   
   bst.delete(40)
   
   print("Search for 40:", bst.search(40))
   print('Inorder traversal after deleting 40:', bst.inorder_traversal())
   ```
   - Creates a BST and inserts multiple nodes
   - Demonstrates search operation
   - Shows in-order traversal (sorted output)
   - Deletes a node and verifies deletion

### 4. **BST Properties and Rules**

   **Binary Search Tree Property**:
   - For any node with key `k`:
     - All nodes in left subtree have keys < `k`
     - All nodes in right subtree have keys > `k`
     - This property must be maintained after every operation

   **Tree Structure Example** (after inserting `[50, 30, 20, 40, 70, 60, 80]`):
   ```
           50
          /  \
        30    70
       / \   / \
     20  40 60  80
   ```

   **In-order Traversal Result**: `[20, 30, 40, 50, 60, 70, 80]`
   - Always produces sorted output in BST

### 5. **Key Features**

   - **Recursive Implementation**: 
     - All operations use recursion for elegant tree navigation
     - Natural fit for tree data structures
     - Clean and readable code
   
   - **BST Property Maintenance**:
     - Insert maintains order during insertion
     - Delete maintains order after removal
     - Search leverages order for efficiency
   
   - **Complete Operations**:
     - Insert: Add new nodes
     - Search: Find existing nodes
     - Delete: Remove nodes (handles all cases)
     - Traversal: Visit nodes in sorted order
   
   - **Edge Case Handling**:
     - Empty tree (root is None)
     - Leaf nodes (no children)
     - Nodes with one child
     - Nodes with two children

### 6. **Deletion Cases Explained**

   **Case 1: Node with no children (leaf)**:
   - Simply remove the node
   - Return `None` to parent

   **Case 2: Node with one child**:
   - Replace node with its child
   - Return the child to parent

   **Case 3: Node with two children**:
   - Find inorder successor (minimum in right subtree)
   - Copy successor's key to current node
   - Delete the successor node
   - Maintains BST property

### 7. **Time Complexity**

   - **Insert**: O(h) where h is height, O(log n) for balanced tree, O(n) worst case
   - **Search**: O(h) where h is height, O(log n) for balanced tree, O(n) worst case
   - **Delete**: O(h) where h is height, O(log n) for balanced tree, O(n) worst case
   - **In-order Traversal**: O(n) - must visit all nodes

   **Note**: For a balanced BST, h = log n. For a skewed tree (worst case), h = n.

### 8. **Usage Examples**

   ```python
   # Create empty BST
   bst = BinarySearchTree()
   
   # Insert nodes
   bst.insert(50)
   bst.insert(30)
   bst.insert(70)
   
   # Search for a node
   node = bst.search(30)
   if node:
       print(f"Found: {node.key}")
   
   # In-order traversal (sorted)
   sorted_keys = bst.inorder_traversal()
   print(sorted_keys)  # [30, 50, 70]
   
   # Delete a node
   bst.delete(30)
   print(bst.inorder_traversal())  # [50, 70]
   ```

### 9. **Tree Visualization**

   **After inserting `[50, 30, 20, 40, 70, 60, 80]`**:
   ```
           50
          /  \
        30    70
       / \   / \
     20  40 60  80
   ```

   **After deleting 40**:
   ```
           50
          /  \
        30    70
       /     / \
     20    60  80
   ```

### 10. **Why In-order Traversal?**

   In-order traversal (Left → Root → Right) in a BST:
   - Always produces keys in sorted (ascending) order
   - Useful for printing sorted data
   - Can be used to validate BST property
   - Common in tree-based sorting algorithms

This implementation demonstrates the use of:
- **Classes**: Object-oriented design with TreeNode and BinarySearchTree classes
- **Recursion**: Recursive methods for tree operations
- **Tree Data Structures**: Hierarchical data organization
- **Binary Trees**: Each node has at most two children
- **Search Algorithms**: Efficient search using tree structure
- **Tree Traversal**: Visiting nodes in specific order
- **Data Structure Operations**: Insert, search, delete operations
- **Helper Methods**: Private methods for internal operations
- **Tree Properties**: Maintaining BST invariant
- **Algorithm Design**: Recursive problem-solving approach
