"""
Tree operations module for binary tree manipulation.

This module provides a comprehensive set of operations for creating, modifying,
and querying binary trees. All operations use path-based navigation where:
- 'L' indicates traversal to the left child
- 'R' indicates traversal to the right child

Path examples: "", "L", "R", "LL", "LR", "RL", "RR", "LLR", "RRL", etc.

Author: FOSSEE Candidate
Version: 1.0.0
"""

from __future__ import annotations
from typing import Any, Optional, Tuple
from copy import deepcopy

from .node import Node


# =============================================================================
# CUSTOM EXCEPTIONS
# =============================================================================

class TreeError(Exception):
    """Base exception for all tree-related errors."""
    pass


class InvalidPathError(TreeError):
    """
    Raised when a path string is invalid or malformed.
    
    A valid path contains only 'L' and 'R' characters (case-insensitive).
    """
    pass


class NodeNotFoundError(TreeError):
    """
    Raised when a node cannot be found at the specified path.
    
    This occurs when traversing a path that leads to a None child
    before reaching the destination.
    """
    pass


class NodeExistsError(TreeError):
    """
    Raised when attempting to add a node where one already exists
    and overwrite is not permitted.
    """
    pass


class InvalidOperationError(TreeError):
    """
    Raised when an operation is invalid for the current tree state.
    """
    pass


# =============================================================================
# INTERNAL HELPER FUNCTIONS
# =============================================================================

def _validate_path(path: str) -> str:
    """
    Validate and normalize a path string.
    
    Args:
        path: A string containing 'L' and 'R' characters.
    
    Returns:
        The normalized (uppercase) path string.
    
    Raises:
        InvalidPathError: If path contains invalid characters.
        TypeError: If path is not a string.
    """
    if not isinstance(path, str):
        raise TypeError(f"path must be a string, got {type(path).__name__}")
    
    normalized = path.upper()
    
    for i, char in enumerate(normalized):
        if char not in ('L', 'R'):
            raise InvalidPathError(
                f"Invalid character '{path[i]}' at position {i} in path '{path}'. "
                f"Path must contain only 'L' (left) and 'R' (right) characters."
            )
    
    return normalized


def _traverse_to_parent(root: Node, path: str) -> Tuple[Node, str]:
    """
    Traverse to the parent of the target node and return the final direction.
    
    Args:
        root: The root node of the tree.
        path: A validated path string (non-empty).
    
    Returns:
        A tuple of (parent_node, final_direction) where final_direction is 'L' or 'R'.
    
    Raises:
        NodeNotFoundError: If any intermediate node in the path is missing.
    """
    current = root
    
    # Traverse to parent (all but last character)
    for i, direction in enumerate(path[:-1]):
        if direction == 'L':
            if current.left is None:
                traversed = path[:i+1]
                raise NodeNotFoundError(
                    f"Cannot traverse path '{path}': no node exists at '{traversed}'. "
                    f"Missing intermediate node at position {i}."
                )
            current = current.left
        else:  # direction == 'R'
            if current.right is None:
                traversed = path[:i+1]
                raise NodeNotFoundError(
                    f"Cannot traverse path '{path}': no node exists at '{traversed}'. "
                    f"Missing intermediate node at position {i}."
                )
            current = current.right
    
    return current, path[-1]


def _traverse_to_node(root: Node, path: str) -> Node:
    """
    Traverse the tree and return the node at the specified path.
    
    Args:
        root: The root node of the tree.
        path: A validated path string.
    
    Returns:
        The node at the specified path.
    
    Raises:
        NodeNotFoundError: If the node at the path does not exist.
    """
    if not path:
        return root
    
    current = root
    
    for i, direction in enumerate(path):
        if direction == 'L':
            if current.left is None:
                traversed = path[:i+1]
                raise NodeNotFoundError(
                    f"No node exists at path '{traversed}'. "
                    f"Path traversal failed at position {i}."
                )
            current = current.left
        else:  # direction == 'R'
            if current.right is None:
                traversed = path[:i+1]
                raise NodeNotFoundError(
                    f"No node exists at path '{traversed}'. "
                    f"Path traversal failed at position {i}."
                )
            current = current.right
    
    return current


def _copy_subtree(node: Optional[Node]) -> Optional[Node]:
    """
    Create a deep copy of a subtree.
    
    Args:
        node: The root of the subtree to copy, or None.
    
    Returns:
        A deep copy of the subtree, or None if input is None.
    """
    if node is None:
        return None
    return deepcopy(node)


# =============================================================================
# PUBLIC API FUNCTIONS
# =============================================================================

def create_tree(value: Any) -> Node:
    """
    Create a new binary tree with a single root node.
    
    This is the primary factory function for creating new trees.
    
    Args:
        value: The value to store in the root node.
    
    Returns:
        A new Node instance serving as the tree's root.
    
    Example:
        >>> root = create_tree(10)
        >>> print(root.value)
        10
        >>> print(root.left, root.right)
        None None
    
    Complexity:
        Time: O(1)
        Space: O(1)
    """
    return Node(value)


def add_node_by_path(
    root: Node,
    path: str,
    value: Any,
    *,
    overwrite: bool = False
) -> Node:
    """
    Add a new node at the specified path in the tree.
    
    The path specifies the location relative to the root where the new
    node should be inserted. All intermediate nodes in the path must
    already exist.
    
    Args:
        root: The root node of the tree.
        path: Path string (e.g., "L", "LR", "RRL"). Empty string is invalid
              for adding nodes (use create_tree instead).
        value: The value for the new node.
        overwrite: If True, replace existing node at path. If False (default),
                   raise NodeExistsError if a node already exists at path.
    
    Returns:
        The newly created node.
    
    Raises:
        TypeError: If root is not a Node or path is not a string.
        InvalidPathError: If path is empty or contains invalid characters.
        NodeNotFoundError: If intermediate nodes in the path don't exist.
        NodeExistsError: If a node exists at path and overwrite is False.
    
    Example:
        >>> root = create_tree(10)
        >>> add_node_by_path(root, "L", 5)
        Node(value=5, left=None, right=None)
        >>> add_node_by_path(root, "R", 15)
        Node(value=15, left=None, right=None)
        >>> add_node_by_path(root, "LR", 7)  # Add right child to left node
        Node(value=7, left=None, right=None)
    
    Complexity:
        Time: O(n) where n is the length of the path
        Space: O(1)
    
    API Contract:
        - Path must be non-empty and contain only 'L' and 'R' characters.
        - All intermediate nodes must exist prior to calling this function.
        - By default, attempting to overwrite an existing node raises an error.
        - Set overwrite=True to replace existing nodes.
    """
    if not isinstance(root, Node):
        raise TypeError(f"root must be a Node instance, got {type(root).__name__}")
    
    normalized_path = _validate_path(path)
    
    if not normalized_path:
        raise InvalidPathError(
            "Cannot add node at empty path. Use create_tree() to create a root node, "
            "or use edit_node_value() to modify the root's value."
        )
    
    # Traverse to the parent node
    parent, final_direction = _traverse_to_parent(root, normalized_path)
    
    # Check if target position already has a node
    existing_node = parent.left if final_direction == 'L' else parent.right
    
    if existing_node is not None and not overwrite:
        raise NodeExistsError(
            f"A node already exists at path '{path}' with value {existing_node.value!r}. "
            f"Use overwrite=True to replace it, or use edit_node_value() to modify its value."
        )
    
    # Create and attach the new node
    new_node = Node(value)
    
    if final_direction == 'L':
        parent.left = new_node
    else:
        parent.right = new_node
    
    return new_node


def delete_node_by_path(root: Node, path: str) -> Optional[Node]:
    """
    Delete the node at the specified path and return the deleted subtree.
    
    This operation removes the node at the specified path along with all
    its descendants. The deleted subtree is returned for potential use
    or inspection.
    
    Args:
        root: The root node of the tree.
        path: Path string to the node to delete. Empty string deletes
              the entire tree (returns the root).
    
    Returns:
        The deleted node (with its subtree intact), or None if path was
        empty and delete_tree semantics apply.
    
    Raises:
        TypeError: If root is not a Node or path is not a string.
        InvalidPathError: If path contains invalid characters.
        NodeNotFoundError: If no node exists at the specified path.
    
    Example:
        >>> root = create_tree(10)
        >>> add_node_by_path(root, "L", 5)
        >>> add_node_by_path(root, "LL", 3)
        >>> deleted = delete_node_by_path(root, "L")
        >>> print(deleted.value)  # Returns the deleted subtree
        5
        >>> print(root.left)  # Left child is now None
        None
    
    Complexity:
        Time: O(n) where n is the length of the path
        Space: O(1)
    
    API Contract:
        - The node at the specified path must exist.
        - Empty path is a special case: use delete_tree() for explicit semantics.
        - The deleted subtree maintains its structure and can be reattached elsewhere.
    """
    if not isinstance(root, Node):
        raise TypeError(f"root must be a Node instance, got {type(root).__name__}")
    
    normalized_path = _validate_path(path)
    
    # Special case: empty path means delete root (whole tree)
    if not normalized_path:
        raise InvalidOperationError(
            "Cannot delete root node via delete_node_by_path() with empty path. "
            "Use delete_tree() to delete the entire tree, which returns the old root."
        )
    
    # Traverse to parent of target node
    parent, final_direction = _traverse_to_parent(root, normalized_path)
    
    # Get the node to delete
    if final_direction == 'L':
        target_node = parent.left
        if target_node is None:
            raise NodeNotFoundError(
                f"No node exists at path '{path}'. Cannot delete non-existent node."
            )
        parent.left = None
    else:
        target_node = parent.right
        if target_node is None:
            raise NodeNotFoundError(
                f"No node exists at path '{path}'. Cannot delete non-existent node."
            )
        parent.right = None
    
    return target_node


def delete_tree(root: Node) -> Node:
    """
    Delete an entire tree and return the old root.
    
    This function is semantically equivalent to "detaching" the tree
    from its reference. The returned root can be used for inspection
    or discarded.
    
    Args:
        root: The root node of the tree to delete.
    
    Returns:
        The original root node (tree is intact but caller should
        discard their reference to consider it "deleted").
    
    Raises:
        TypeError: If root is not a Node instance.
    
    Example:
        >>> root = create_tree(10)
        >>> add_node_by_path(root, "L", 5)
        >>> old_root = delete_tree(root)
        >>> root = None  # Caller discards reference
        >>> # old_root still contains the tree if needed for inspection
    
    Note:
        In Python, true deletion happens through garbage collection
        when no references remain. This function provides explicit
        semantics for "I'm done with this tree."
    
    Complexity:
        Time: O(1)
        Space: O(1)
    """
    if not isinstance(root, Node):
        raise TypeError(f"root must be a Node instance, got {type(root).__name__}")
    
    # Return the root; caller is expected to discard their reference
    return root


def edit_node_value(root: Node, path: str, new_value: Any) -> Node:
    """
    Edit the value of an existing node at the specified path.
    
    This operation modifies the value of a node in-place without
    affecting its children or position in the tree.
    
    Args:
        root: The root node of the tree.
        path: Path string to the target node. Empty string targets the root.
        new_value: The new value to assign to the node.
    
    Returns:
        The modified node.
    
    Raises:
        TypeError: If root is not a Node or path is not a string.
        InvalidPathError: If path contains invalid characters.
        NodeNotFoundError: If no node exists at the specified path.
    
    Example:
        >>> root = create_tree(10)
        >>> add_node_by_path(root, "L", 5)
        >>> edit_node_value(root, "L", 50)
        Node(value=50, left=None, right=None)
        >>> print(root.left.value)
        50
        >>> edit_node_value(root, "", 100)  # Edit root
        Node(value=100, left=Node(50), right=None)
    
    Complexity:
        Time: O(n) where n is the length of the path
        Space: O(1)
    
    API Contract:
        - The node at the specified path must exist.
        - Empty path is valid and targets the root node.
        - Node's children are preserved; only value changes.
    """
    if not isinstance(root, Node):
        raise TypeError(f"root must be a Node instance, got {type(root).__name__}")
    
    normalized_path = _validate_path(path)
    
    # Find the target node
    target_node = _traverse_to_node(root, normalized_path)
    
    # Update the value
    target_node.value = new_value
    
    return target_node


def get_subtree_by_path(root: Node, path: str, *, copy: bool = True) -> Node:
    """
    Get the subtree rooted at the specified path.
    
    By default, returns a deep copy of the subtree to prevent unintended
    modifications to the original tree. Set copy=False for a reference
    to the actual node (use with caution).
    
    Args:
        root: The root node of the tree.
        path: Path string to the subtree root. Empty string returns
              the entire tree.
        copy: If True (default), return a deep copy. If False, return
              a reference to the actual node.
    
    Returns:
        The node at the specified path (or a copy of it).
    
    Raises:
        TypeError: If root is not a Node or path is not a string.
        InvalidPathError: If path contains invalid characters.
        NodeNotFoundError: If no node exists at the specified path.
    
    Example:
        >>> root = create_tree(10)
        >>> add_node_by_path(root, "L", 5)
        >>> add_node_by_path(root, "LL", 3)
        >>> subtree = get_subtree_by_path(root, "L")
        >>> print(subtree.value)
        5
        >>> print(subtree.left.value)
        3
    
    Complexity:
        Time: O(n + m) where n is path length and m is subtree size (if copy=True)
        Space: O(m) where m is subtree size (if copy=True), else O(1)
    
    API Contract:
        - The node at the specified path must exist.
        - Empty path is valid and returns the root (or copy of entire tree).
        - Default behavior creates a copy for safety.
    """
    if not isinstance(root, Node):
        raise TypeError(f"root must be a Node instance, got {type(root).__name__}")
    
    normalized_path = _validate_path(path)
    
    # Find the target node
    target_node = _traverse_to_node(root, normalized_path)
    
    if copy:
        return _copy_subtree(target_node)
    else:
        return target_node


# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def get_node_count(root: Optional[Node]) -> int:
    """
    Count the total number of nodes in the tree.
    
    Args:
        root: The root node of the tree, or None for empty tree.
    
    Returns:
        The total number of nodes in the tree.
    
    Complexity:
        Time: O(n) where n is the number of nodes
        Space: O(h) where h is the height of the tree (recursion stack)
    """
    if root is None:
        return 0
    return 1 + get_node_count(root.left) + get_node_count(root.right)


def get_tree_height(root: Optional[Node]) -> int:
    """
    Get the height of the tree.
    
    Height is defined as the number of edges on the longest path
    from root to a leaf. An empty tree has height -1, a single
    node has height 0.
    
    Args:
        root: The root node of the tree, or None for empty tree.
    
    Returns:
        The height of the tree.
    
    Complexity:
        Time: O(n) where n is the number of nodes
        Space: O(h) where h is the height of the tree (recursion stack)
    """
    if root is None:
        return -1
    return 1 + max(get_tree_height(root.left), get_tree_height(root.right))


def find_path_to_value(root: Optional[Node], target_value: Any) -> Optional[str]:
    """
    Find the path from root to a node with the specified value.
    
    If multiple nodes have the same value, returns the path to the
    first one found (in pre-order traversal: root, left, right).
    
    Args:
        root: The root node of the tree, or None.
        target_value: The value to search for.
    
    Returns:
        The path string to the node, or None if not found.
        Empty string indicates the value is at the root.
    
    Example:
        >>> root = create_tree(10)
        >>> add_node_by_path(root, "L", 5)
        >>> add_node_by_path(root, "LR", 7)
        >>> find_path_to_value(root, 7)
        'LR'
    
    Complexity:
        Time: O(n) where n is the number of nodes
        Space: O(h) where h is the height of the tree
    """
    if root is None:
        return None
    
    if root.value == target_value:
        return ""
    
    # Search left subtree
    if root.left is not None:
        left_result = find_path_to_value(root.left, target_value)
        if left_result is not None:
            return "L" + left_result
    
    # Search right subtree
    if root.right is not None:
        right_result = find_path_to_value(root.right, target_value)
        if right_result is not None:
            return "R" + right_result
    
    return None
