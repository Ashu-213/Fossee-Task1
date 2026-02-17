"""
Node module for binary tree implementation.

This module provides the Node class which serves as the fundamental building
block for binary tree data structures. The design is extensible to support
general tree structures while maintaining binary tree semantics.

Author: FOSSEE Candidate
Version: 1.0.0
"""

from __future__ import annotations
from typing import Any, Optional, List


class Node:
    """
    A node in a binary tree structure.
    
    This class represents a single node with a value and optional left/right
    children. The design supports future extension to general trees via the
    children property while maintaining binary tree interface stability.
    
    Attributes:
        value: The data stored in this node. Can be any type.
        left: Reference to the left child node, or None if absent.
        right: Reference to the right child node, or None if absent.
    
    Example:
        >>> root = Node(10)
        >>> root.left = Node(5)
        >>> root.right = Node(15)
        >>> print(root)
        Node(value=10, left=Node(5), right=Node(15))
    
    Design Notes:
        - The class is designed for extensibility to general trees.
        - The `children` property provides a list view of child nodes.
        - Binary tree semantics are enforced through left/right attributes.
        - No hard-coded assumptions about value types are made.
    """
    
    __slots__ = ('_value', '_left', '_right')
    
    def __init__(
        self,
        value: Any,
        left: Optional[Node] = None,
        right: Optional[Node] = None
    ) -> None:
        """
        Initialize a new Node.
        
        Args:
            value: The data to store in this node. Can be any hashable or
                   unhashable type.
            left: Optional left child node. Defaults to None.
            right: Optional right child node. Defaults to None.
        
        Raises:
            TypeError: If left or right is not None or a Node instance.
        """
        self._value = value
        self.left = left  # Uses setter for validation
        self.right = right  # Uses setter for validation
    
    @property
    def value(self) -> Any:
        """Get the value stored in this node."""
        return self._value
    
    @value.setter
    def value(self, new_value: Any) -> None:
        """Set the value stored in this node."""
        self._value = new_value
    
    @property
    def left(self) -> Optional[Node]:
        """Get the left child node."""
        return self._left
    
    @left.setter
    def left(self, node: Optional[Node]) -> None:
        """
        Set the left child node.
        
        Args:
            node: A Node instance or None.
        
        Raises:
            TypeError: If node is not None or a Node instance.
        """
        if node is not None and not isinstance(node, Node):
            raise TypeError(
                f"left child must be a Node instance or None, got {type(node).__name__}"
            )
        self._left = node
    
    @property
    def right(self) -> Optional[Node]:
        """Get the right child node."""
        return self._right
    
    @right.setter
    def right(self, node: Optional[Node]) -> None:
        """
        Set the right child node.
        
        Args:
            node: A Node instance or None.
        
        Raises:
            TypeError: If node is not None or a Node instance.
        """
        if node is not None and not isinstance(node, Node):
            raise TypeError(
                f"right child must be a Node instance or None, got {type(node).__name__}"
            )
        self._right = node
    
    @property
    def children(self) -> List[Optional[Node]]:
        """
        Get a list of child nodes for general tree compatibility.
        
        This property provides forward compatibility with general tree
        structures. For binary trees, it returns [left, right].
        
        Returns:
            A list containing [left_child, right_child]. Elements may be None.
        
        Note:
            This is a read-only property. To modify children, use the
            left and right setters directly.
        """
        return [self._left, self._right]
    
    def is_leaf(self) -> bool:
        """
        Check if this node is a leaf node (has no children).
        
        Returns:
            True if both left and right children are None, False otherwise.
        """
        return self._left is None and self._right is None
    
    def has_left(self) -> bool:
        """Check if this node has a left child."""
        return self._left is not None
    
    def has_right(self) -> bool:
        """Check if this node has a right child."""
        return self._right is not None
    
    def child_count(self) -> int:
        """
        Count the number of non-None children.
        
        Returns:
            Integer count of children (0, 1, or 2 for binary trees).
        """
        count = 0
        if self._left is not None:
            count += 1
        if self._right is not None:
            count += 1
        return count
    
    def __repr__(self) -> str:
        """
        Return a detailed string representation for debugging.
        
        Returns:
            A string showing the node's value and children structure.
        """
        left_repr = f"Node({self._left.value})" if self._left else "None"
        right_repr = f"Node({self._right.value})" if self._right else "None"
        return f"Node(value={self._value!r}, left={left_repr}, right={right_repr})"
    
    def __str__(self) -> str:
        """
        Return a concise string representation.
        
        Returns:
            A string showing just the node's value.
        """
        return f"Node({self._value!r})"
    
    def __eq__(self, other: object) -> bool:
        """
        Check equality with another node.
        
        Two nodes are equal if they have the same value and their
        subtrees are structurally identical.
        
        Args:
            other: Another object to compare with.
        
        Returns:
            True if nodes are structurally equal, False otherwise.
        """
        if not isinstance(other, Node):
            return NotImplemented
        return (
            self._value == other._value and
            self._left == other._left and
            self._right == other._right
        )
    
    def __hash__(self) -> int:
        """
        Nodes are not hashable by default due to mutability.
        
        Raises:
            TypeError: Always, as Node instances are mutable.
        """
        raise TypeError("Node instances are mutable and cannot be hashed")
