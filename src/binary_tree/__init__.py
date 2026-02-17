"""
Binary Tree Package
===================

A production-quality Python package for binary tree operations with YAML integration.

This package provides:
- Node class for tree construction
- Path-based tree operations (add, delete, edit, get subtree)
- Tree visualization (printing)
- YAML serialization/deserialization with round-trip integrity

Quick Start:
    >>> from binary_tree import create_tree, add_node_by_path, print_tree
    >>> root = create_tree(10)
    >>> add_node_by_path(root, "L", 5)
    >>> add_node_by_path(root, "R", 15)
    >>> print_tree(root)
    [10]
    ├── L: [5]
    └── R: [15]

Author: FOSSEE Candidate
Version: 1.0.0
License: MIT
"""

__version__ = "1.0.0"
__author__ = "FOSSEE Candidate"

# =============================================================================
# NODE CLASS
# =============================================================================

from .node import Node

# =============================================================================
# TREE OPERATIONS
# =============================================================================

from .tree_ops import (
    # Factory function
    create_tree,
    
    # Path-based operations
    add_node_by_path,
    delete_node_by_path,
    delete_tree,
    edit_node_value,
    get_subtree_by_path,
    
    # Utility functions
    get_node_count,
    get_tree_height,
    find_path_to_value,
    
    # Exceptions
    TreeError,
    InvalidPathError,
    NodeNotFoundError,
    NodeExistsError,
    InvalidOperationError,
)

# =============================================================================
# TREE PRINTING
# =============================================================================

from .printer import (
    print_tree,
    tree_to_string,
    print_tree_simple,
    print_tree_sample_format,
    print_inorder,
    print_preorder,
    print_postorder,
    get_inorder_values,
    get_preorder_values,
    get_postorder_values,
)

# =============================================================================
# YAML I/O
# =============================================================================

from .yaml_io import (
    build_tree_from_yaml,
    write_tree_to_yaml,
    tree_to_yaml_string,
    build_tree_from_yaml_string,
    validate_yaml_file,
    
    # Exceptions
    YAMLError,
    YAMLParseError,
    YAMLStructureError,
    YAMLFileError,
)

# =============================================================================
# PUBLIC API DEFINITION
# =============================================================================

__all__ = [
    # Version info
    "__version__",
    "__author__",
    
    # Node class
    "Node",
    
    # Tree creation
    "create_tree",
    
    # Path-based operations
    "add_node_by_path",
    "delete_node_by_path",
    "delete_tree",
    "edit_node_value",
    "get_subtree_by_path",
    
    # Utility functions
    "get_node_count",
    "get_tree_height",
    "find_path_to_value",
    
    # Printing functions
    "print_tree",
    "tree_to_string",
    "print_tree_simple",
    "print_tree_sample_format",
    "print_inorder",
    "print_preorder",
    "print_postorder",
    "get_inorder_values",
    "get_preorder_values",
    "get_postorder_values",
    
    # YAML I/O
    "build_tree_from_yaml",
    "write_tree_to_yaml",
    "tree_to_yaml_string",
    "build_tree_from_yaml_string",
    "validate_yaml_file",
    
    # Exceptions
    "TreeError",
    "InvalidPathError",
    "NodeNotFoundError",
    "NodeExistsError",
    "InvalidOperationError",
    "YAMLError",
    "YAMLParseError",
    "YAMLStructureError",
    "YAMLFileError",
]
