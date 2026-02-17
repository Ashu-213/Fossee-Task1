"""
YAML I/O module for binary tree serialization and deserialization.

This module provides functions for reading binary trees from YAML files
and writing binary trees to YAML files. The YAML format is designed to
be human-readable and maintains a direct mapping to tree structure.

YAML Format:
    value: 10
    left:
      value: 5
      left:
        value: 3
    right:
      value: 15

Author: FOSSEE Candidate
Version: 1.0.0
"""

from __future__ import annotations
from typing import Any, Dict, Optional, Union
from pathlib import Path
import yaml

from .node import Node


# =============================================================================
# CUSTOM EXCEPTIONS
# =============================================================================

class YAMLError(Exception):
    """Base exception for YAML-related errors."""
    pass


class YAMLParseError(YAMLError):
    """Raised when YAML parsing fails due to invalid content."""
    pass


class YAMLStructureError(YAMLError):
    """Raised when YAML has valid syntax but invalid tree structure."""
    pass


class YAMLFileError(YAMLError):
    """Raised when file operations fail."""
    pass


# =============================================================================
# INTERNAL HELPER FUNCTIONS
# =============================================================================

def _validate_yaml_node(
    data: Any,
    path: str = "root"
) -> None:
    """
    Validate that a parsed YAML structure represents a valid tree node.
    
    Args:
        data: The parsed YAML data to validate.
        path: The path to this node for error messages.
    
    Raises:
        YAMLStructureError: If the structure is invalid.
    """
    if data is None:
        return  # None is valid (represents absent node)
    
    if not isinstance(data, dict):
        raise YAMLStructureError(
            f"Invalid node structure at '{path}': expected a dictionary "
            f"with 'value' key, got {type(data).__name__}."
        )
    
    if 'value' not in data:
        raise YAMLStructureError(
            f"Missing required 'value' key at '{path}'. "
            f"Each node must have a 'value' field. Found keys: {list(data.keys())}"
        )
    
    # Check for unexpected keys
    valid_keys = {'value', 'left', 'right'}
    invalid_keys = set(data.keys()) - valid_keys
    if invalid_keys:
        raise YAMLStructureError(
            f"Invalid keys at '{path}': {invalid_keys}. "
            f"Valid keys are: {valid_keys}"
        )
    
    # Recursively validate children
    if 'left' in data and data['left'] is not None:
        _validate_yaml_node(data['left'], f"{path}.left")
    
    if 'right' in data and data['right'] is not None:
        _validate_yaml_node(data['right'], f"{path}.right")


def _dict_to_node(data: Optional[Dict[str, Any]]) -> Optional[Node]:
    """
    Recursively convert a dictionary to a Node tree.
    
    Args:
        data: A dictionary with 'value', optional 'left', and optional 'right'.
    
    Returns:
        A Node tree, or None if data is None.
    """
    if data is None:
        return None
    
    value = data['value']
    left_data = data.get('left')
    right_data = data.get('right')
    
    left_node = _dict_to_node(left_data)
    right_node = _dict_to_node(right_data)
    
    return Node(value, left=left_node, right=right_node)


def _node_to_dict(node: Optional[Node]) -> Optional[Dict[str, Any]]:
    """
    Recursively convert a Node tree to a dictionary.
    
    Args:
        node: The root node to convert.
    
    Returns:
        A dictionary representation, or None if node is None.
    """
    if node is None:
        return None
    
    result: Dict[str, Any] = {'value': node.value}
    
    # Only include left/right if they exist
    if node.left is not None:
        result['left'] = _node_to_dict(node.left)
    
    if node.right is not None:
        result['right'] = _node_to_dict(node.right)
    
    return result


def _normalize_path(file_path: Union[str, Path]) -> Path:
    """
    Normalize and validate a file path.
    
    Args:
        file_path: A string or Path object.
    
    Returns:
        A Path object.
    
    Raises:
        TypeError: If file_path is not a string or Path.
    """
    if isinstance(file_path, str):
        return Path(file_path)
    elif isinstance(file_path, Path):
        return file_path
    else:
        raise TypeError(
            f"file_path must be a string or Path, got {type(file_path).__name__}"
        )


# =============================================================================
# PUBLIC API FUNCTIONS
# =============================================================================

def build_tree_from_yaml(file_path: Union[str, Path]) -> Node:
    """
    Build a binary tree from a YAML file.
    
    The YAML file must follow the expected format with 'value', 
    optional 'left', and optional 'right' keys at each node level.
    
    Expected YAML Format:
        value: 10
        left:
          value: 5
          left:
            value: 3
        right:
          value: 15
    
    Args:
        file_path: Path to the YAML file.
    
    Returns:
        The root Node of the constructed tree.
    
    Raises:
        TypeError: If file_path is not a string or Path.
        YAMLFileError: If the file cannot be read.
        YAMLParseError: If the YAML syntax is invalid.
        YAMLStructureError: If the YAML structure doesn't match expected format.
    
    Example:
        >>> root = build_tree_from_yaml("tree.yaml")
        >>> print(root.value)
        10
        >>> print(root.left.value)
        5
    
    Complexity:
        Time: O(n) where n is the number of nodes
        Space: O(n) for the tree structure
    
    API Contract:
        - File must exist and be readable.
        - YAML must have valid syntax.
        - Root level must have a 'value' key.
        - 'left' and 'right' are optional at any level.
        - Invalid keys will raise an error.
    """
    path = _normalize_path(file_path)
    
    # Check file existence
    if not path.exists():
        raise YAMLFileError(
            f"File not found: '{path}'. Please provide a valid file path."
        )
    
    if not path.is_file():
        raise YAMLFileError(
            f"Path is not a file: '{path}'. Expected a YAML file."
        )
    
    # Read and parse YAML
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        raise YAMLParseError(
            f"Failed to parse YAML file '{path}': {e}"
        ) from e
    except IOError as e:
        raise YAMLFileError(
            f"Failed to read file '{path}': {e}"
        ) from e
    
    # Handle empty file
    if data is None:
        raise YAMLStructureError(
            f"YAML file '{path}' is empty. Expected a tree structure with 'value' key."
        )
    
    # Validate structure
    _validate_yaml_node(data)
    
    # Convert to tree
    root = _dict_to_node(data)
    
    return root


def write_tree_to_yaml(
    root: Node,
    file_path: Union[str, Path],
    *,
    overwrite: bool = True
) -> None:
    """
    Write a binary tree to a YAML file.
    
    The output format is human-readable and can be loaded back using
    build_tree_from_yaml() (round-trip integrity).
    
    Output Format:
        value: 10
        left:
          value: 5
          left:
            value: 3
        right:
          value: 15
    
    Args:
        root: The root node of the tree to serialize.
        file_path: Path where the YAML file will be written.
        overwrite: If True (default), overwrite existing file.
                   If False, raise error if file exists.
    
    Raises:
        TypeError: If root is not a Node or file_path is invalid type.
        YAMLFileError: If the file cannot be written or exists when overwrite=False.
    
    Example:
        >>> root = create_tree(10)
        >>> add_node_by_path(root, "L", 5)
        >>> write_tree_to_yaml(root, "output.yaml")
        # Creates file with:
        # value: 10
        # left:
        #   value: 5
    
    Complexity:
        Time: O(n) where n is the number of nodes
        Space: O(n) for the dictionary representation
    
    API Contract:
        - Root must be a valid Node instance.
        - Parent directory must exist.
        - By default, existing files are overwritten.
        - Output is deterministic (same tree always produces same YAML).
    """
    if not isinstance(root, Node):
        raise TypeError(f"root must be a Node instance, got {type(root).__name__}")
    
    path = _normalize_path(file_path)
    
    # Check overwrite policy
    if path.exists() and not overwrite:
        raise YAMLFileError(
            f"File already exists: '{path}'. Set overwrite=True to replace it."
        )
    
    # Check parent directory exists
    if path.parent and not path.parent.exists():
        raise YAMLFileError(
            f"Parent directory does not exist: '{path.parent}'. "
            f"Please create it first."
        )
    
    # Convert tree to dictionary
    data = _node_to_dict(root)
    
    # Write YAML with deterministic output
    try:
        with open(path, 'w', encoding='utf-8') as f:
            yaml.safe_dump(
                data,
                f,
                default_flow_style=False,
                sort_keys=False,  # Preserve insertion order
                allow_unicode=True,
                indent=2
            )
    except IOError as e:
        raise YAMLFileError(
            f"Failed to write file '{path}': {e}"
        ) from e


def tree_to_yaml_string(root: Node) -> str:
    """
    Convert a binary tree to a YAML string.
    
    This function provides the same output as write_tree_to_yaml()
    but returns a string instead of writing to a file.
    
    Args:
        root: The root node of the tree.
    
    Returns:
        A YAML-formatted string representation of the tree.
    
    Raises:
        TypeError: If root is not a Node instance.
    
    Example:
        >>> root = create_tree(10)
        >>> add_node_by_path(root, "L", 5)
        >>> yaml_str = tree_to_yaml_string(root)
        >>> print(yaml_str)
        value: 10
        left:
          value: 5
    """
    if not isinstance(root, Node):
        raise TypeError(f"root must be a Node instance, got {type(root).__name__}")
    
    data = _node_to_dict(root)
    
    return yaml.safe_dump(
        data,
        default_flow_style=False,
        sort_keys=False,
        allow_unicode=True,
        indent=2
    )


def build_tree_from_yaml_string(yaml_string: str) -> Node:
    """
    Build a binary tree from a YAML string.
    
    This function provides the same functionality as build_tree_from_yaml()
    but reads from a string instead of a file.
    
    Args:
        yaml_string: A YAML-formatted string representing a tree.
    
    Returns:
        The root Node of the constructed tree.
    
    Raises:
        TypeError: If yaml_string is not a string.
        YAMLParseError: If the YAML syntax is invalid.
        YAMLStructureError: If the structure doesn't match expected format.
    
    Example:
        >>> yaml_str = '''
        ... value: 10
        ... left:
        ...   value: 5
        ... '''
        >>> root = build_tree_from_yaml_string(yaml_str)
        >>> print(root.value)
        10
    """
    if not isinstance(yaml_string, str):
        raise TypeError(
            f"yaml_string must be a string, got {type(yaml_string).__name__}"
        )
    
    try:
        data = yaml.safe_load(yaml_string)
    except yaml.YAMLError as e:
        raise YAMLParseError(f"Failed to parse YAML string: {e}") from e
    
    if data is None:
        raise YAMLStructureError(
            "YAML string is empty. Expected a tree structure with 'value' key."
        )
    
    _validate_yaml_node(data)
    
    return _dict_to_node(data)


def validate_yaml_file(file_path: Union[str, Path]) -> bool:
    """
    Validate that a YAML file contains a valid tree structure.
    
    This function checks both YAML syntax and structural validity
    without constructing the actual tree.
    
    Args:
        file_path: Path to the YAML file to validate.
    
    Returns:
        True if the file contains a valid tree structure.
    
    Raises:
        TypeError: If file_path is not a string or Path.
        YAMLFileError: If the file cannot be read.
        YAMLParseError: If the YAML syntax is invalid.
        YAMLStructureError: If the structure is invalid.
    """
    path = _normalize_path(file_path)
    
    if not path.exists():
        raise YAMLFileError(f"File not found: '{path}'")
    
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        raise YAMLParseError(f"Invalid YAML syntax in '{path}': {e}") from e
    except IOError as e:
        raise YAMLFileError(f"Failed to read '{path}': {e}") from e
    
    if data is None:
        raise YAMLStructureError(f"YAML file '{path}' is empty.")
    
    _validate_yaml_node(data)
    
    return True
