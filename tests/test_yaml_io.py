"""
Comprehensive tests for YAML I/O module.

This test suite covers:
- YAML reading and parsing
- YAML writing
- Round-trip integrity
- Error handling
- Edge cases

Author: FOSSEE Candidate
"""

import pytest
import tempfile
import os
from pathlib import Path

from binary_tree import (
    Node,
    create_tree,
    add_node_by_path,
    build_tree_from_yaml,
    write_tree_to_yaml,
    tree_to_yaml_string,
    build_tree_from_yaml_string,
    validate_yaml_file,
    get_node_count,
    YAMLError,
    YAMLParseError,
    YAMLStructureError,
    YAMLFileError,
)


# =============================================================================
# FIXTURES
# =============================================================================

@pytest.fixture
def sample_yaml_content():
    """Provide sample YAML content."""
    return """value: 10
left:
  value: 5
  left:
    value: 3
  right:
    value: 7
right:
  value: 15
  right:
    value: 20
"""


@pytest.fixture
def simple_yaml_content():
    """Provide simple YAML content."""
    return """value: 42
"""


@pytest.fixture
def temp_yaml_file(sample_yaml_content):
    """Create a temporary YAML file."""
    with tempfile.NamedTemporaryFile(
        mode='w',
        suffix='.yaml',
        delete=False,
        encoding='utf-8'
    ) as f:
        f.write(sample_yaml_content)
        temp_path = f.name
    
    yield temp_path
    
    # Cleanup
    if os.path.exists(temp_path):
        os.remove(temp_path)


@pytest.fixture
def temp_output_dir():
    """Create a temporary directory for output files."""
    temp_dir = tempfile.mkdtemp()
    yield temp_dir
    
    # Cleanup
    import shutil
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)


# =============================================================================
# BUILD TREE FROM YAML TESTS
# =============================================================================

class TestBuildTreeFromYAML:
    """Tests for build_tree_from_yaml function."""
    
    def test_build_from_file(self, temp_yaml_file):
        """Test building tree from YAML file."""
        root = build_tree_from_yaml(temp_yaml_file)
        
        assert root.value == 10
        assert root.left.value == 5
        assert root.right.value == 15
        assert root.left.left.value == 3
        assert root.left.right.value == 7
        assert root.right.right.value == 20
    
    def test_build_from_path_object(self, temp_yaml_file):
        """Test building tree from Path object."""
        root = build_tree_from_yaml(Path(temp_yaml_file))
        assert root.value == 10
    
    def test_build_single_node(self, temp_output_dir):
        """Test building single-node tree."""
        yaml_path = os.path.join(temp_output_dir, "single.yaml")
        with open(yaml_path, 'w') as f:
            f.write("value: 42\n")
        
        root = build_tree_from_yaml(yaml_path)
        
        assert root.value == 42
        assert root.left is None
        assert root.right is None
    
    def test_build_left_only_tree(self, temp_output_dir):
        """Test building tree with only left children."""
        yaml_content = """value: 10
left:
  value: 5
  left:
    value: 3
"""
        yaml_path = os.path.join(temp_output_dir, "left_only.yaml")
        with open(yaml_path, 'w') as f:
            f.write(yaml_content)
        
        root = build_tree_from_yaml(yaml_path)
        
        assert root.value == 10
        assert root.left.value == 5
        assert root.left.left.value == 3
        assert root.right is None
    
    def test_build_right_only_tree(self, temp_output_dir):
        """Test building tree with only right children."""
        yaml_content = """value: 10
right:
  value: 15
  right:
    value: 20
"""
        yaml_path = os.path.join(temp_output_dir, "right_only.yaml")
        with open(yaml_path, 'w') as f:
            f.write(yaml_content)
        
        root = build_tree_from_yaml(yaml_path)
        
        assert root.value == 10
        assert root.right.value == 15
        assert root.right.right.value == 20
        assert root.left is None
    
    def test_build_file_not_found(self):
        """Test error when file doesn't exist."""
        with pytest.raises(YAMLFileError, match="File not found"):
            build_tree_from_yaml("nonexistent.yaml")
    
    def test_build_invalid_yaml_syntax(self, temp_output_dir):
        """Test error on invalid YAML syntax."""
        yaml_path = os.path.join(temp_output_dir, "invalid.yaml")
        with open(yaml_path, 'w') as f:
            f.write("value: {\nunbalanced")
        
        with pytest.raises(YAMLParseError, match="Failed to parse"):
            build_tree_from_yaml(yaml_path)
    
    def test_build_missing_value_key(self, temp_output_dir):
        """Test error when 'value' key is missing."""
        yaml_path = os.path.join(temp_output_dir, "no_value.yaml")
        with open(yaml_path, 'w') as f:
            f.write("left:\n  value: 5\n")
        
        with pytest.raises(YAMLStructureError, match="Missing required 'value' key"):
            build_tree_from_yaml(yaml_path)
    
    def test_build_empty_file(self, temp_output_dir):
        """Test error on empty file."""
        yaml_path = os.path.join(temp_output_dir, "empty.yaml")
        with open(yaml_path, 'w') as f:
            f.write("")
        
        with pytest.raises(YAMLStructureError, match="empty"):
            build_tree_from_yaml(yaml_path)
    
    def test_build_invalid_keys(self, temp_output_dir):
        """Test error on invalid keys in YAML."""
        yaml_path = os.path.join(temp_output_dir, "invalid_keys.yaml")
        with open(yaml_path, 'w') as f:
            f.write("value: 10\nfoo: bar\n")
        
        with pytest.raises(YAMLStructureError, match="Invalid keys"):
            build_tree_from_yaml(yaml_path)
    
    def test_build_invalid_path_type(self):
        """Test error on invalid path type."""
        with pytest.raises(TypeError, match="must be a string or Path"):
            build_tree_from_yaml(123)


# =============================================================================
# WRITE TREE TO YAML TESTS
# =============================================================================

class TestWriteTreeToYAML:
    """Tests for write_tree_to_yaml function."""
    
    def test_write_simple_tree(self, temp_output_dir):
        """Test writing a simple tree."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "R", 15)
        
        yaml_path = os.path.join(temp_output_dir, "output.yaml")
        write_tree_to_yaml(root, yaml_path)
        
        # Verify file exists and can be read back
        assert os.path.exists(yaml_path)
        
        loaded = build_tree_from_yaml(yaml_path)
        assert loaded.value == 10
        assert loaded.left.value == 5
        assert loaded.right.value == 15
    
    def test_write_complex_tree(self, temp_output_dir):
        """Test writing a complex tree."""
        root = create_tree(50)
        add_node_by_path(root, "L", 25)
        add_node_by_path(root, "R", 75)
        add_node_by_path(root, "LL", 10)
        add_node_by_path(root, "LR", 30)
        add_node_by_path(root, "RL", 60)
        add_node_by_path(root, "RR", 90)
        
        yaml_path = os.path.join(temp_output_dir, "complex.yaml")
        write_tree_to_yaml(root, yaml_path)
        
        loaded = build_tree_from_yaml(yaml_path)
        assert get_node_count(loaded) == 7
    
    def test_write_single_node(self, temp_output_dir):
        """Test writing single-node tree."""
        root = create_tree(42)
        
        yaml_path = os.path.join(temp_output_dir, "single.yaml")
        write_tree_to_yaml(root, yaml_path)
        
        loaded = build_tree_from_yaml(yaml_path)
        assert loaded.value == 42
        assert loaded.left is None
        assert loaded.right is None
    
    def test_write_overwrite_existing(self, temp_output_dir):
        """Test overwriting existing file."""
        yaml_path = os.path.join(temp_output_dir, "overwrite.yaml")
        
        # Write first tree
        root1 = create_tree(10)
        write_tree_to_yaml(root1, yaml_path)
        
        # Overwrite with second tree
        root2 = create_tree(20)
        write_tree_to_yaml(root2, yaml_path, overwrite=True)
        
        loaded = build_tree_from_yaml(yaml_path)
        assert loaded.value == 20
    
    def test_write_no_overwrite_raises_error(self, temp_output_dir):
        """Test error when overwrite=False and file exists."""
        yaml_path = os.path.join(temp_output_dir, "no_overwrite.yaml")
        
        root = create_tree(10)
        write_tree_to_yaml(root, yaml_path)
        
        with pytest.raises(YAMLFileError, match="already exists"):
            write_tree_to_yaml(root, yaml_path, overwrite=False)
    
    def test_write_invalid_root_type(self, temp_output_dir):
        """Test error on invalid root type."""
        yaml_path = os.path.join(temp_output_dir, "invalid.yaml")
        
        with pytest.raises(TypeError, match="root must be a Node"):
            write_tree_to_yaml("not a node", yaml_path)
    
    def test_write_nonexistent_directory(self):
        """Test error when parent directory doesn't exist."""
        root = create_tree(10)
        
        with pytest.raises(YAMLFileError, match="Parent directory does not exist"):
            write_tree_to_yaml(root, "/nonexistent/path/file.yaml")


# =============================================================================
# YAML STRING CONVERSION TESTS
# =============================================================================

class TestYAMLStringConversion:
    """Tests for YAML string conversion functions."""
    
    def test_tree_to_yaml_string(self):
        """Test converting tree to YAML string."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        
        yaml_str = tree_to_yaml_string(root)
        
        assert "value: 10" in yaml_str
        assert "left:" in yaml_str
        assert "value: 5" in yaml_str
    
    def test_build_tree_from_yaml_string(self):
        """Test building tree from YAML string."""
        yaml_str = """value: 10
left:
  value: 5
right:
  value: 15
"""
        root = build_tree_from_yaml_string(yaml_str)
        
        assert root.value == 10
        assert root.left.value == 5
        assert root.right.value == 15
    
    def test_yaml_string_round_trip(self):
        """Test YAML string round-trip conversion."""
        # Create original tree
        original = create_tree(100)
        add_node_by_path(original, "L", 50)
        add_node_by_path(original, "R", 150)
        add_node_by_path(original, "LL", 25)
        
        # Convert to string and back
        yaml_str = tree_to_yaml_string(original)
        restored = build_tree_from_yaml_string(yaml_str)
        
        # Verify structure
        assert restored.value == 100
        assert restored.left.value == 50
        assert restored.right.value == 150
        assert restored.left.left.value == 25
    
    def test_build_from_invalid_yaml_string(self):
        """Test error on invalid YAML string."""
        with pytest.raises(YAMLParseError):
            build_tree_from_yaml_string("value: {\nunbalanced")
    
    def test_build_from_empty_yaml_string(self):
        """Test error on empty YAML string."""
        with pytest.raises(YAMLStructureError, match="empty"):
            build_tree_from_yaml_string("")
    
    def test_tree_to_yaml_string_invalid_root(self):
        """Test error on invalid root type."""
        with pytest.raises(TypeError, match="root must be a Node"):
            tree_to_yaml_string("not a node")


# =============================================================================
# VALIDATE YAML FILE TESTS
# =============================================================================

class TestValidateYAMLFile:
    """Tests for validate_yaml_file function."""
    
    def test_validate_valid_file(self, temp_yaml_file):
        """Test validation of valid YAML file."""
        assert validate_yaml_file(temp_yaml_file) is True
    
    def test_validate_nonexistent_file(self):
        """Test validation of non-existent file."""
        with pytest.raises(YAMLFileError, match="File not found"):
            validate_yaml_file("nonexistent.yaml")
    
    def test_validate_invalid_structure(self, temp_output_dir):
        """Test validation catches invalid structure."""
        yaml_path = os.path.join(temp_output_dir, "invalid.yaml")
        with open(yaml_path, 'w') as f:
            f.write("foo: bar\n")
        
        with pytest.raises(YAMLStructureError, match="Missing required 'value' key"):
            validate_yaml_file(yaml_path)


# =============================================================================
# ROUND-TRIP INTEGRITY TESTS
# =============================================================================

class TestRoundTripIntegrity:
    """Tests for YAML round-trip integrity."""
    
    def test_file_round_trip(self, temp_output_dir):
        """Test YAML file round-trip integrity."""
        # Create original tree
        original = create_tree(10)
        add_node_by_path(original, "L", 5)
        add_node_by_path(original, "R", 15)
        add_node_by_path(original, "LL", 3)
        add_node_by_path(original, "LR", 7)
        add_node_by_path(original, "RL", 12)
        add_node_by_path(original, "RR", 20)
        
        yaml_path = os.path.join(temp_output_dir, "roundtrip.yaml")
        
        # Write and read back
        write_tree_to_yaml(original, yaml_path)
        restored = build_tree_from_yaml(yaml_path)
        
        # Verify all values
        assert restored.value == original.value
        assert restored.left.value == original.left.value
        assert restored.right.value == original.right.value
        assert restored.left.left.value == original.left.left.value
        assert restored.left.right.value == original.left.right.value
        assert restored.right.left.value == original.right.left.value
        assert restored.right.right.value == original.right.right.value
        
        # Verify node count
        assert get_node_count(restored) == get_node_count(original)
    
    def test_multiple_round_trips(self, temp_output_dir):
        """Test multiple consecutive round-trips."""
        yaml_path = os.path.join(temp_output_dir, "multi_roundtrip.yaml")
        
        tree = create_tree(1)
        add_node_by_path(tree, "L", 2)
        add_node_by_path(tree, "R", 3)
        
        # Perform multiple round-trips
        for i in range(3):
            write_tree_to_yaml(tree, yaml_path)
            tree = build_tree_from_yaml(yaml_path)
        
        # Verify structure preserved
        assert tree.value == 1
        assert tree.left.value == 2
        assert tree.right.value == 3
    
    def test_round_trip_various_value_types(self, temp_output_dir):
        """Test round-trip with various value types."""
        yaml_path = os.path.join(temp_output_dir, "types.yaml")
        
        # Integer
        tree = create_tree(42)
        write_tree_to_yaml(tree, yaml_path)
        loaded = build_tree_from_yaml(yaml_path)
        assert loaded.value == 42
        
        # Float
        tree = create_tree(3.14159)
        write_tree_to_yaml(tree, yaml_path)
        loaded = build_tree_from_yaml(yaml_path)
        assert abs(loaded.value - 3.14159) < 0.0001
        
        # String
        tree = create_tree("hello")
        write_tree_to_yaml(tree, yaml_path)
        loaded = build_tree_from_yaml(yaml_path)
        assert loaded.value == "hello"
        
        # Boolean
        tree = create_tree(True)
        write_tree_to_yaml(tree, yaml_path)
        loaded = build_tree_from_yaml(yaml_path)
        assert loaded.value is True


# =============================================================================
# DEEP TREE TESTS
# =============================================================================

class TestDeepTrees:
    """Tests for deep tree structures (depth > 5)."""
    
    def test_deep_tree_yaml_round_trip(self, temp_output_dir):
        """Test YAML round-trip for deep tree."""
        # Create tree with depth 6
        root = create_tree(1)
        add_node_by_path(root, "L", 2)
        add_node_by_path(root, "LL", 3)
        add_node_by_path(root, "LLL", 4)
        add_node_by_path(root, "LLLL", 5)
        add_node_by_path(root, "LLLLL", 6)
        add_node_by_path(root, "LLLLLL", 7)  # Depth 6
        
        yaml_path = os.path.join(temp_output_dir, "deep.yaml")
        
        write_tree_to_yaml(root, yaml_path)
        loaded = build_tree_from_yaml(yaml_path)
        
        # Verify deep structure
        current = loaded
        for expected_value in range(1, 8):
            assert current.value == expected_value
            if expected_value < 7:
                current = current.left
    
    def test_deep_tree_from_yaml_string(self):
        """Test building deep tree from YAML string."""
        yaml_str = """value: 1
left:
  value: 2
  left:
    value: 3
    left:
      value: 4
      left:
        value: 5
        left:
          value: 6
"""
        root = build_tree_from_yaml_string(yaml_str)
        
        # Verify depth
        current = root
        depth = 0
        while current is not None:
            depth += 1
            current = current.left
        
        assert depth == 6


# =============================================================================
# DETERMINISM TESTS
# =============================================================================

class TestDeterminism:
    """Tests for deterministic output."""
    
    def test_yaml_output_is_deterministic(self, temp_output_dir):
        """Test that YAML output is deterministic."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "R", 15)
        add_node_by_path(root, "LL", 3)
        add_node_by_path(root, "LR", 7)
        
        # Generate YAML multiple times
        outputs = [tree_to_yaml_string(root) for _ in range(5)]
        
        # All outputs should be identical
        assert all(output == outputs[0] for output in outputs)
    
    def test_yaml_key_order_preserved(self):
        """Test that key order is preserved in output."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "R", 15)
        
        yaml_str = tree_to_yaml_string(root)
        lines = yaml_str.strip().split('\n')
        
        # Check that 'value' comes before 'left' and 'right'
        value_idx = None
        left_idx = None
        right_idx = None
        
        for i, line in enumerate(lines):
            if line.startswith('value:') and value_idx is None:
                value_idx = i
            elif line.startswith('left:') and left_idx is None:
                left_idx = i
            elif line.startswith('right:') and right_idx is None:
                right_idx = i
        
        # 'value' should come first at root level
        assert value_idx < left_idx < right_idx
