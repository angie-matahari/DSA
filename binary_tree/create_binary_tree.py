from collections import deque
from typing import Optional


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# class BinaryTree:
#     def __init__(self, root):
#         self.root = Node(root)

#     def insert(self, value):
#         self._insert_recursively(self.root, value)
    
#     def _insert_recursively(self, current_node, value):
#         if value < current_node.value:
#             if current_node.left is None:
#                 current_node.left = Node(value)
#             else:
#                 self._insert_recursively(current_node.left, value)
#         else:
#             if current_node.right is None:
#                 current_node.right = Node(value)
#             else:
#                 self._insert_recursively(current_node.right, value)


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, node, value):
        if node is None:
            node = Node(value)
            if self.root is None:
                self.root = node
            return node

        if value < node.value:
            node.left = self.insert(node.left, value)
        elif value > node.value:
            node.right = self.insert(node.right, value)
        else:
            print("Value already exists in the tree.")
        return node
    
    def inoder_tranversal(self, node):
        if node is None:
            return
        self.inoder_tranversal(node.left)
        print(node.value)
        self.inoder_tranversal(node.right)

    def preorder_traversal(self, node):
        if node is None:
            return
        print(node.value)
        self.preorder_traversal(node.left)
        self.preorder_traversal(node.right)

    def postorder_traversal(self, node):
        if node is None:
            return
        self.postorder_traversal(node.left)
        self.postorder_traversal(node.right)
        print(node.value)

    def search(self, node, value):
        if node is None or node.value == value:
            return node
        if value < node.value:
            return self.search(node.left, value)
        return self.search(node.right, value)
    
    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    # I do not understand this
    def delete(self, node, value):
        if node is None:
            return node
        if value < node.value:
            node.left = self.delete(node.left, value)
        elif value > node.value:
            node.right = self.delte(node.right, value)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            temp = self._min_value_node(node.right)
            node.value = temp.value
            node.right = self.delete(node.right, temp.value)
        return node

    def dfs_iterative(self, node):
        if node is None:
            return
        stack = []
        stack.append(node)
        while stack:
            current = stack.pop()
            print(current.value)
            if current.right:
                stack.append(current.right)
            if current.left:
                stack.append(current.left)

    def dfs_recursive(self, node):
        if node is None:
            return
        print(node.value)
        l = self.dfs_recursive(node.left)
        print(l)
        r = self.dfs_recursive(node.right)
        print(r)

    def bfs_iterative(self, node):
        if node is None:
            return
        queue = deque()
        queue.append(node)
        while queue:
            current = queue.popleft()
            print(current.value)
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)

# bad maxDepth
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[Node]) -> int:
        max_depth = 0
        if root is None:
            return max_depth
        stack = []
        stack.append(root)
        current_depth = 1

        while stack:
            current_node = stack.pop()
            if current_node.right:
                stack.append(current_node.right)
            if current_node.left:
                stack.append(current_node.left)
            if current_node.right or current_node.left:
                current_depth += 1
            max_depth = max(current_depth, max_depth)
        return max_depth
        

if __name__ == "__main__":
    tree = BinaryTree()
    root_value = 10
    tree.root = tree.insert(tree.root, root_value)

    values_to_insert = [10, 5, 15, 3, 7, 12, 18]
    for value in values_to_insert:
        tree.insert(tree.root, value)

    print("Inorder Traversal:")
    tree.inoder_tranversal(tree.root)
    print("Preorder Traversal:")
    tree.preorder_traversal(tree.root)
    print("Postorder Traversal:")
    tree.postorder_traversal(tree.root)
    # The tree is now created with the specified values.
    print("DFS Iterative Traversal:")
    tree.dfs_iterative(tree.root)
    print("DFS Recursive Traversal:")
    tree.dfs_recursive(tree.root)
    print("BFS Iterative Traversal:")
    tree.bfs_iterative(tree.root)
