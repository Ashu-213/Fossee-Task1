"""
Tree printing module for binary tree visualization.

This module provides functions for visualizing binary trees in a human-readable
hierarchical format. The printing logic is completely isolated from core tree
operations to maintain separation of concerns.

Author: FOSSEE Candidate
Version: 1.0.0
"""

from __future__ import annotations
from typing import Optional, List, TextIO
import sys

from .node import Node


# =============================================================================
# CONSTANTS
# =============================================================================

# Box-drawing characters for tree visualization
BRANCH_MID = "├── "      # Branch to a non-last child
BRANCH_LAST = "└── "     # Branch to the last child
VERTICAL = "│   "        # Vertical line continuation
SPACE = "    "           # Space for alignment


# =============================================================================
# INTERNAL HELPER FUNCTIONS
# =============================================================================

def _build_tree_lines(
    node: Optional[Node],
    prefix: str = "",
    is_left: bool = True,
    is_root: bool = True
) -> List[str]:
    """
    Recursively build lines for tree visualization.
    
    This function generates a list of strings representing the tree
    in a hierarchical format with box-drawing characters.
    
    Args:
        node: The current node being processed.
        prefix: The prefix string for indentation.
        is_left: Whether this node is a left child.
        is_root: Whether this is the root node.
    
    Returns:
        A list of strings, each representing one line of output.
    """
    if node is None:
        return []
    
    lines: List[str] = []
    
    # Build the current node's line
    if is_root:
        lines.append(f"{node.value}")
    else:
        connector = BRANCH_LAST if not is_left else BRANCH_MID
        lines.append(f"{prefix}{connector}{node.value}")
    
    # Calculate the new prefix for children
    if is_root:
        child_prefix = ""
    else:
        child_prefix = prefix + (SPACE if not is_left else VERTICAL)
    
    # Process children: left first, then right
    # We need to know if each child is the "last" to use correct connector
    children = []
    if node.left is not None:
        children.append(('left', node.left))
    if node.right is not None:
        children.append(('right', node.right))
    
    for i, (position, child) in enumerate(children):
        is_last_child = (i == len(children) - 1)
        child_lines = _build_tree_lines(
            child,
            prefix=child_prefix,
            is_left=not is_last_child,
            is_root=False
        )
        lines.extend(child_lines)
    
    return lines


def _build_tree_lines_labeled(
    node: Optional[Node],
    prefix: str = "",
    position_label: str = "",
    is_last: bool = True
) -> List[str]:
    """
    Build tree lines with explicit left/right labels.
    
    This format explicitly shows 'L:' and 'R:' prefixes for children,
    making the tree structure unambiguous.
    
    Args:
        node: The current node being processed.
        prefix: The prefix string for indentation.
        position_label: Label like "L:" or "R:" for this node.
        is_last: Whether this is the last child of its parent.
    
    Returns:
        A list of strings representing the tree.
    """
    if node is None:
        return []
    
    lines: List[str] = []
    
    # Build current node's line
    if not position_label:  # Root node
        lines.append(f"[{node.value}]")
    else:
        connector = BRANCH_LAST if is_last else BRANCH_MID
        lines.append(f"{prefix}{connector}{position_label} [{node.value}]")
    
    # Calculate child prefix
    if not position_label:
        child_prefix = ""
    else:
        child_prefix = prefix + (SPACE if is_last else VERTICAL)
    
    # Determine which children exist
    has_left = node.left is not None
    has_right = node.right is not None
    
    # Process left child
    if has_left:
        left_lines = _build_tree_lines_labeled(
            node.left,
            prefix=child_prefix,
            position_label="L:",
            is_last=not has_right  # Left is last only if no right child
        )
        lines.extend(left_lines)
    
    # Process right child
    if has_right:
        right_lines = _build_tree_lines_labeled(
            node.right,
            prefix=child_prefix,
            position_label="R:",
            is_last=True  # Right is always last when present
        )
        lines.extend(right_lines)
    
    return lines


def _format_node_value(value) -> str:
    """
    Format a node's value for display.
    
    Args:
        value: The value to format.
    
    Returns:
        A string representation of the value.
    """
    if isinstance(value, str):
        return f'"{value}"'
    return str(value)


# =============================================================================
# PUBLIC API FUNCTIONS
# =============================================================================

def print_tree(
    root: Optional[Node],
    *,
    labeled: bool = True,
    file: TextIO = None
) -> None:
    """
    Print the binary tree in a hierarchical format.
    
    This function outputs a visual representation of the tree structure
    using box-drawing characters. The output is deterministic and
    reproducible.
    
    Args:
        root: The root node of the tree, or None for empty tree.
        labeled: If True (default), show L:/R: labels for children.
                 If False, show a simpler unlabeled format.
        file: Output file stream. Defaults to sys.stdout.
    
    Output Format (labeled=True):
        [10]
        ├── L: [5]
        │   ├── L: [3]
        │   └── R: [7]
        └── R: [15]
            └── R: [20]
    
    Output Format (labeled=False):
        10
        ├── 5
        │   ├── 3
        │   └── 7
        └── 15
            └── 20
    
    Example:
        >>> root = create_tree(10)
        >>> add_node_by_path(root, "L", 5)
        >>> add_node_by_path(root, "R", 15)
        >>> print_tree(root)
        [10]
        ├── L: [5]
        └── R: [15]
    
    Complexity:
        Time: O(n) where n is the number of nodes
        Space: O(n) for building the output lines
    
    Note:
        Output is always deterministic: left children appear before
        right children at each level.
    """
    if file is None:
        file = sys.stdout
    
    if root is None:
        print("(empty tree)", file=file)
        return
    
    if labeled:
        lines = _build_tree_lines_labeled(root)
    else:
        lines = _build_tree_lines(root)
    
    for line in lines:
        print(line, file=file)


def tree_to_string(
    root: Optional[Node],
    *,
    labeled: bool = True
) -> str:
    """
    Convert the tree to a string representation.
    
    This function returns the same output as print_tree() but as a
    string instead of printing to stdout.
    
    Args:
        root: The root node of the tree, or None for empty tree.
        labeled: If True (default), show L:/R: labels for children.
    
    Returns:
        A string representation of the tree.
    
    Example:
        >>> root = create_tree(10)
        >>> add_node_by_path(root, "L", 5)
        >>> s = tree_to_string(root)
        >>> print(s)
        [10]
        └── L: [5]
    """
    if root is None:
        return "(empty tree)"
    
    if labeled:
        lines = _build_tree_lines_labeled(root)
    else:
        lines = _build_tree_lines(root)
    
    return "\n".join(lines)


def print_tree_simple(root: Optional[Node], file: TextIO = None) -> None:
    """
    Print the tree in a simple indented format.
    
    This provides an alternative visualization that's easier to parse
    programmatically while still being human-readable.
    
    Args:
        root: The root node of the tree, or None for empty tree.
        file: Output file stream. Defaults to sys.stdout.
    
    Output Format:
        10
          L: 5
            L: 3
            R: 7
          R: 15
            R: 20
    """
    if file is None:
        file = sys.stdout
    
    if root is None:
        print("(empty tree)", file=file)
        return
    
    def _print_recursive(node: Node, indent: int, label: str) -> None:
        prefix = "  " * indent
        if label:
            print(f"{prefix}{label}: {node.value}", file=file)
        else:
            print(f"{prefix}{node.value}", file=file)
        
        if node.left is not None:
            _print_recursive(node.left, indent + 1, "L")
        if node.right is not None:
            _print_recursive(node.right, indent + 1, "R")
    
    _print_recursive(root, 0, "")


def print_inorder(root: Optional[Node], file: TextIO = None) -> None:
    """
    Print node values in in-order traversal (left, root, right).
    
    Args:
        root: The root node of the tree, or None.
        file: Output file stream. Defaults to sys.stdout.
    """
    if file is None:
        file = sys.stdout
    
    values = get_inorder_values(root)
    print(" -> ".join(str(v) for v in values), file=file)


def print_preorder(root: Optional[Node], file: TextIO = None) -> None:
    """
    Print node values in pre-order traversal (root, left, right).
    
    Args:
        root: The root node of the tree, or None.
        file: Output file stream. Defaults to sys.stdout.
    """
    if file is None:
        file = sys.stdout
    
    values = get_preorder_values(root)
    print(" -> ".join(str(v) for v in values), file=file)


def print_postorder(root: Optional[Node], file: TextIO = None) -> None:
    """
    Print node values in post-order traversal (left, right, root).
    
    Args:
        root: The root node of the tree, or None.
        file: Output file stream. Defaults to sys.stdout.
    """
    if file is None:
        file = sys.stdout
    
    values = get_postorder_values(root)
    print(" -> ".join(str(v) for v in values), file=file)


# =============================================================================
# TRAVERSAL VALUE GETTERS
# =============================================================================

def get_inorder_values(root: Optional[Node]) -> List:
    """
    Get node values in in-order traversal.
    
    Args:
        root: The root node, or None.
    
    Returns:
        List of values in in-order sequence.
    """
    if root is None:
        return []
    
    result = []
    result.extend(get_inorder_values(root.left))
    result.append(root.value)
    result.extend(get_inorder_values(root.right))
    return result


def get_preorder_values(root: Optional[Node]) -> List:
    """
    Get node values in pre-order traversal.
    
    Args:
        root: The root node, or None.
    
    Returns:
        List of values in pre-order sequence.
    """
    if root is None:
        return []
    
    result = [root.value]
    result.extend(get_preorder_values(root.left))
    result.extend(get_preorder_values(root.right))
    return result


def get_postorder_values(root: Optional[Node]) -> List:
    """
    Get node values in post-order traversal.
    
    Args:
        root: The root node, or None.
    
    Returns:
        List of values in post-order sequence.
    """
    if root is None:
        return []
    
    result = []
    result.extend(get_postorder_values(root.left))
    result.extend(get_postorder_values(root.right))
    result.append(root.value)
    return result


# =============================================================================
# SAMPLE-COMPATIBLE OUTPUT FORMAT
# =============================================================================

def print_tree_sample_format(root: Optional[Node], file: TextIO = None) -> None:
    """
    Print tree in the FOSSEE sample output format.
    
    This format matches the expected output from the screening task:
        Root:10
        L---5
        L---3
        R---7
        R---15
        L---12
        R---18
    
    Args:
        root: The root node of the tree, or None.
        file: Output file stream. Defaults to sys.stdout.
    """
    if file is None:
        file = sys.stdout
    
    if root is None:
        print("(empty tree)", file=file)
        return
    
    def _print_recursive(node: Optional[Node], prefix: str, direction: str) -> None:
        if direction == "":
            # Root node
            print(f"Root:{node.value}", file=file)
        else:
            print(f"{prefix}{direction}---{node.value}", file=file)
        
        # Calculate new prefix for children
        new_prefix = prefix + "    " if direction else ""
        
        if node.left is not None:
            _print_recursive(node.left, new_prefix, "L")
        if node.right is not None:
            _print_recursive(node.right, new_prefix, "R")
    
    _print_recursive(root, "", "")
