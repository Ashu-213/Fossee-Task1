# Binary Tree Package

A production-quality Python package for binary tree implementation with YAML integration.

**FOSSEE IIT Bombay Screening Task 1**

---                                                                                                               

## Overview

This package provides a comprehensive, pip-installable implementation of a binary tree data structure with the following features:

- **Clean Object-Oriented Design**: Extensible `Node` class with clear interfaces
- **Path-Based Operations**: Intuitive navigation using 'L' (left) and 'R' (right) path strings
- **YAML Integration**: Full serialization/deserialization with round-trip integrity
- **Robust Error Handling**: Clear exception hierarchy with informative messages
- **Deterministic Behavior**: Stable output ordering and reproducible operations
- **Type Hints**: Full type annotations for all public APIs
- **Comprehensive Testing**: Extensive test coverage including edge cases

---

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Install from Source

```bash
# Clone or download the project
cd task1_binary_tree

# Install the package with development dependencies (for testing)
pip install -e ".[dev]"
```

### Install Dependencies Only

```bash
pip install -r requirements.txt
```

---

## Pip Commands Reference

### Common Installation Commands

```bash
# Install from source (local directory)
pip install .

# Install in development/editable mode
pip install -e .

# Install with development dependencies
pip install -e ".[dev]"

# Install dependencies only
pip install -r requirements.txt

# Install with full path
pip install /path/to/Task1
```

### Verification Commands

```bash
# Verify package is installed
pip list | findstr binary_tree          # Windows
pip list | grep binary_tree             # Linux/Mac

# Show detailed package information
pip show binary_tree

# Check if package can be imported
python -c "import binary_tree; print(binary_tree.__version__)"
```

### Testing Commands

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=binary_tree --cov-report=term-missing

# Run specific test file
pytest tests/test_tree_ops.py -v
pytest tests/test_yaml_io.py -v
```

### Uninstall Command

```bash
# Uninstall the package
pip uninstall binary_tree -y
```

### Quick Demo (After Installation)

```bash
python -c "from binary_tree import create_tree, add_node_by_path, print_tree; root = create_tree(10); add_node_by_path(root, 'L', 5); add_node_by_path(root, 'R', 15); print_tree(root)"
```

---

## Project Structure

```
task1_binary_tree/
│
├── pyproject.toml          # Modern Python packaging configuration
├── README.md               # This documentation file
├── requirements.txt        # Runtime dependencies
├── .gitignore             # Git ignore patterns
│
├── src/
│   └── binary_tree/
│       ├── __init__.py     # Package exports and public API
│       ├── node.py         # Node class implementation
│       ├── tree_ops.py     # Tree operations (create, add, delete, edit)
│       ├── yaml_io.py      # YAML serialization/deserialization
│       └── printer.py      # Tree visualization utilities
│
├── tests/
│   ├── __init__.py         # Test package initialization
│   ├── test_tree_ops.py    # Tests for tree operations
│   └── test_yaml_io.py     # Tests for YAML I/O
│
└── examples/
    ├── test_script.py      # Comprehensive demonstration script
    └── test.yaml           # Sample YAML tree file
```

---

## Usage Examples

### Basic Tree Creation

```python
from binary_tree import create_tree, add_node_by_path, print_tree

# Create a tree with root value 10
root = create_tree(10)

# Add children using path strings
add_node_by_path(root, "L", 5)    # Left child
add_node_by_path(root, "R", 15)   # Right child
add_node_by_path(root, "LL", 3)   # Left-left grandchild
add_node_by_path(root, "LR", 7)   # Left-right grandchild

# Visualize the tree
print_tree(root)
```

Output:
```
[10]
├── L: [5]
│   ├── L: [3]
│   └── R: [7]
└── R: [15]
```

### Path-Based Navigation

Paths are strings composed of 'L' (left) and 'R' (right) characters:

| Path | Description |
|------|-------------|
| `""` | Root node |
| `"L"` | Left child of root |
| `"R"` | Right child of root |
| `"LL"` | Left child of left child |
| `"LR"` | Right child of left child |
| `"RRL"` | Left child of right child of right child |

### Tree Operations

```python
from binary_tree import (
    create_tree, add_node_by_path, delete_node_by_path,
    edit_node_value, get_subtree_by_path, get_node_count, get_tree_height
)

# Create and populate tree
root = create_tree(50)
add_node_by_path(root, "L", 25)
add_node_by_path(root, "R", 75)

# Edit a node's value
edit_node_value(root, "L", 30)

# Get a subtree (returns a copy by default)
subtree = get_subtree_by_path(root, "L")

# Delete a node and its subtree
deleted = delete_node_by_path(root, "L")

# Get statistics
count = get_node_count(root)
height = get_tree_height(root)
```

### YAML Integration

```python
from binary_tree import build_tree_from_yaml, write_tree_to_yaml, tree_to_yaml_string

# Load tree from YAML file
root = build_tree_from_yaml("examples/test.yaml")

# Write tree to YAML file
write_tree_to_yaml(root, "output.yaml")

# Convert to/from YAML string
yaml_str = tree_to_yaml_string(root)
```

**YAML Format:**
```yaml
value: 10
left:
  value: 5
  left:
    value: 3
right:
  value: 15
```

### Error Handling

The package provides a clear exception hierarchy:

```python
from binary_tree import (
    TreeError,           # Base exception
    InvalidPathError,    # Invalid path string
    NodeNotFoundError,   # Node doesn't exist at path
    NodeExistsError,     # Node already exists (when overwrite=False)
    YAMLError,           # Base YAML exception
    YAMLParseError,      # Invalid YAML syntax
    YAMLStructureError,  # Invalid tree structure in YAML
    YAMLFileError,       # File operation error
)

try:
    add_node_by_path(root, "LXR", 5)  # Invalid character 'X'
except InvalidPathError as e:
    print(f"Invalid path: {e}")
```

---

## API Reference

### Node Class

```python
class Node:
    """A node in a binary tree."""
    
    def __init__(self, value, left=None, right=None): ...
    
    # Properties
    value: Any          # Node's data
    left: Node | None   # Left child
    right: Node | None  # Right child
    children: list      # [left, right] for general tree compatibility
    
    # Methods
    def is_leaf(self) -> bool: ...
    def has_left(self) -> bool: ...
    def has_right(self) -> bool: ...
    def child_count(self) -> int: ...
```

### Tree Operations

| Function | Description |
|----------|-------------|
| `create_tree(value)` | Create a new tree with root value |
| `add_node_by_path(root, path, value, overwrite=False)` | Add node at path |
| `delete_node_by_path(root, path)` | Delete node and return it |
| `delete_tree(root)` | Delete entire tree |
| `edit_node_value(root, path, new_value)` | Modify node's value |
| `get_subtree_by_path(root, path, copy=True)` | Get subtree at path |
| `get_node_count(root)` | Count total nodes |
| `get_tree_height(root)` | Get tree height |
| `find_path_to_value(root, target)` | Find path to value |

### Printing Functions

| Function | Description |
|----------|-------------|
| `print_tree(root, labeled=True)` | Print hierarchical view |
| `tree_to_string(root, labeled=True)` | Get tree as string |
| `print_tree_simple(root)` | Print indented format |
| `print_inorder(root)` | Print in-order traversal |
| `print_preorder(root)` | Print pre-order traversal |
| `print_postorder(root)` | Print post-order traversal |

### YAML I/O

| Function | Description |
|----------|-------------|
| `build_tree_from_yaml(file_path)` | Load tree from YAML file |
| `write_tree_to_yaml(root, file_path, overwrite=True)` | Save tree to YAML |
| `build_tree_from_yaml_string(yaml_str)` | Parse YAML string |
| `tree_to_yaml_string(root)` | Convert tree to YAML string |
| `validate_yaml_file(file_path)` | Validate YAML structure |

---

## Running Tests

The package includes comprehensive tests using pytest.

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=binary_tree --cov-report=term-missing

# Run specific test file
pytest tests/test_tree_ops.py -v
pytest tests/test_yaml_io.py -v
```

---

## Running the Example Script

```bash
# After installing the package
python examples/test_script.py
```

This script demonstrates:
1. Tree creation and node addition
2. Tree visualization methods
3. Path-based operations
4. Node deletion
5. YAML serialization/deserialization
6. Error handling
7. Advanced features

---

## Dependencies

- **PyYAML** (>=6.0): YAML parsing and generation
- **Python** (>=3.8): Type hints and modern syntax

---

## License

MIT License

---

## Author

Ashutosh patidar 
IIT Bombay Screening Task 1
