"""
Comprehensive tests for tree operations module.

This test suite covers:
- Tree creation
- Path-based node operations (add, delete, edit, get subtree)
- Edge cases (empty paths, single nodes, deep trees)
- Error handling and exceptions
- Utility functions

Author: Ashutosh Patidar
"""

import pytest
from binary_tree import (
    Node,
    create_tree,
    add_node_by_path,
    delete_node_by_path,
    delete_tree,
    edit_node_value,
    get_subtree_by_path,
    get_node_count,
    get_tree_height,
    find_path_to_value,
    TreeError,
    InvalidPathError,
    NodeNotFoundError,
    NodeExistsError,
    InvalidOperationError,
)


# =============================================================================
# NODE CLASS TESTS
# =============================================================================

class TestNode:
    """Tests for the Node class."""
    
    def test_node_creation_basic(self):
        """Test basic node creation."""
        node = Node(10)
        assert node.value == 10
        assert node.left is None
        assert node.right is None
    
    def test_node_creation_with_children(self):
        """Test node creation with children."""
        left = Node(5)
        right = Node(15)
        root = Node(10, left=left, right=right)
        
        assert root.value == 10
        assert root.left is left
        assert root.right is right
    
    def test_node_value_types(self):
        """Test node with various value types."""
        assert Node(42).value == 42
        assert Node(3.14).value == 3.14
        assert Node("hello").value == "hello"
        assert Node([1, 2, 3]).value == [1, 2, 3]
        assert Node({'key': 'value'}).value == {'key': 'value'}
        assert Node(None).value is None
    
    def test_node_value_setter(self):
        """Test value modification."""
        node = Node(10)
        node.value = 20
        assert node.value == 20
    
    def test_node_children_setter(self):
        """Test child assignment."""
        root = Node(10)
        left_child = Node(5)
        right_child = Node(15)
        
        root.left = left_child
        root.right = right_child
        
        assert root.left is left_child
        assert root.right is right_child
    
    def test_node_invalid_child_type(self):
        """Test that invalid child types raise TypeError."""
        node = Node(10)
        
        with pytest.raises(TypeError, match="left child must be a Node"):
            node.left = "invalid"
        
        with pytest.raises(TypeError, match="right child must be a Node"):
            node.right = 123
    
    def test_node_is_leaf(self):
        """Test is_leaf method."""
        leaf = Node(10)
        assert leaf.is_leaf() is True
        
        leaf.left = Node(5)
        assert leaf.is_leaf() is False
    
    def test_node_has_left_right(self):
        """Test has_left and has_right methods."""
        node = Node(10)
        assert node.has_left() is False
        assert node.has_right() is False
        
        node.left = Node(5)
        assert node.has_left() is True
        assert node.has_right() is False
    
    def test_node_child_count(self):
        """Test child_count method."""
        node = Node(10)
        assert node.child_count() == 0
        
        node.left = Node(5)
        assert node.child_count() == 1
        
        node.right = Node(15)
        assert node.child_count() == 2
    
    def test_node_children_property(self):
        """Test children property for general tree compatibility."""
        left = Node(5)
        right = Node(15)
        root = Node(10, left=left, right=right)
        
        children = root.children
        assert children == [left, right]
    
    def test_node_repr(self):
        """Test string representation."""
        node = Node(10)
        repr_str = repr(node)
        assert "Node" in repr_str
        assert "10" in repr_str
    
    def test_node_equality(self):
        """Test node equality comparison."""
        node1 = Node(10)
        node2 = Node(10)
        node3 = Node(20)
        
        assert node1 == node2
        assert node1 != node3
    
    def test_node_equality_with_children(self):
        """Test equality with subtree comparison."""
        tree1 = Node(10, left=Node(5), right=Node(15))
        tree2 = Node(10, left=Node(5), right=Node(15))
        tree3 = Node(10, left=Node(5), right=Node(20))
        
        assert tree1 == tree2
        assert tree1 != tree3
    
    def test_node_not_hashable(self):
        """Test that nodes are not hashable."""
        node = Node(10)
        with pytest.raises(TypeError, match="cannot be hashed"):
            hash(node)


# =============================================================================
# CREATE TREE TESTS
# =============================================================================

class TestCreateTree:
    """Tests for create_tree function."""
    
    def test_create_tree_basic(self):
        """Test basic tree creation."""
        root = create_tree(10)
        assert isinstance(root, Node)
        assert root.value == 10
        assert root.left is None
        assert root.right is None
    
    def test_create_tree_various_types(self):
        """Test tree creation with various value types."""
        assert create_tree(42).value == 42
        assert create_tree("root").value == "root"
        assert create_tree(None).value is None


# =============================================================================
# ADD NODE BY PATH TESTS
# =============================================================================

class TestAddNodeByPath:
    """Tests for add_node_by_path function."""
    
    def test_add_left_child(self):
        """Test adding a left child."""
        root = create_tree(10)
        new_node = add_node_by_path(root, "L", 5)
        
        assert root.left is new_node
        assert root.left.value == 5
    
    def test_add_right_child(self):
        """Test adding a right child."""
        root = create_tree(10)
        new_node = add_node_by_path(root, "R", 15)
        
        assert root.right is new_node
        assert root.right.value == 15
    
    def test_add_deep_path(self):
        """Test adding node at deep path."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "LL", 3)
        add_node_by_path(root, "LR", 7)
        
        assert root.left.value == 5
        assert root.left.left.value == 3
        assert root.left.right.value == 7
    
    def test_add_case_insensitive_path(self):
        """Test that paths are case-insensitive."""
        root = create_tree(10)
        add_node_by_path(root, "l", 5)
        add_node_by_path(root, "R", 15)
        
        assert root.left.value == 5
        assert root.right.value == 15
    
    def test_add_empty_path_raises_error(self):
        """Test that empty path raises InvalidPathError."""
        root = create_tree(10)
        
        with pytest.raises(InvalidPathError, match="empty path"):
            add_node_by_path(root, "", 5)
    
    def test_add_invalid_path_character(self):
        """Test that invalid path characters raise error."""
        root = create_tree(10)
        
        with pytest.raises(InvalidPathError, match="Invalid character"):
            add_node_by_path(root, "LXR", 5)
    
    def test_add_missing_intermediate_node(self):
        """Test adding to path with missing intermediate nodes."""
        root = create_tree(10)
        
        with pytest.raises(NodeNotFoundError, match="no node exists"):
            add_node_by_path(root, "LL", 3)  # Missing L
    
    def test_add_node_exists_no_overwrite(self):
        """Test that adding where node exists raises error."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        
        with pytest.raises(NodeExistsError, match="already exists"):
            add_node_by_path(root, "L", 50)
    
    def test_add_node_with_overwrite(self):
        """Test adding with overwrite=True."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        new_node = add_node_by_path(root, "L", 50, overwrite=True)
        
        assert root.left.value == 50
        assert root.left is new_node
    
    def test_add_invalid_root_type(self):
        """Test that invalid root type raises TypeError."""
        with pytest.raises(TypeError, match="root must be a Node"):
            add_node_by_path("not a node", "L", 5)
    
    def test_add_invalid_path_type(self):
        """Test that invalid path type raises TypeError."""
        root = create_tree(10)
        
        with pytest.raises(TypeError, match="path must be a string"):
            add_node_by_path(root, 123, 5)


# =============================================================================
# DELETE NODE BY PATH TESTS
# =============================================================================

class TestDeleteNodeByPath:
    """Tests for delete_node_by_path function."""
    
    def test_delete_leaf_node(self):
        """Test deleting a leaf node."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        
        deleted = delete_node_by_path(root, "L")
        
        assert deleted.value == 5
        assert root.left is None
    
    def test_delete_subtree(self):
        """Test deleting a node with children."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "LL", 3)
        add_node_by_path(root, "LR", 7)
        
        deleted = delete_node_by_path(root, "L")
        
        assert deleted.value == 5
        assert deleted.left.value == 3
        assert deleted.right.value == 7
        assert root.left is None
    
    def test_delete_nonexistent_node(self):
        """Test deleting non-existent node raises error."""
        root = create_tree(10)
        
        with pytest.raises(NodeNotFoundError, match="No node exists"):
            delete_node_by_path(root, "L")
    
    def test_delete_empty_path_raises_error(self):
        """Test that empty path raises InvalidOperationError."""
        root = create_tree(10)
        
        with pytest.raises(InvalidOperationError, match="Cannot delete root"):
            delete_node_by_path(root, "")
    
    def test_delete_invalid_path(self):
        """Test delete with invalid path characters."""
        root = create_tree(10)
        
        with pytest.raises(InvalidPathError):
            delete_node_by_path(root, "LXR")
    
    def test_delete_deep_path(self):
        """Test deleting node at deep path."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "LL", 3)
        add_node_by_path(root, "LLL", 1)
        
        deleted = delete_node_by_path(root, "LLL")
        
        assert deleted.value == 1
        assert root.left.left.left is None


# =============================================================================
# DELETE TREE TESTS
# =============================================================================

class TestDeleteTree:
    """Tests for delete_tree function."""
    
    def test_delete_tree_returns_root(self):
        """Test that delete_tree returns the original root."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        
        old_root = delete_tree(root)
        
        assert old_root is root
        assert old_root.value == 10
        assert old_root.left.value == 5
    
    def test_delete_tree_invalid_root(self):
        """Test delete_tree with invalid root type."""
        with pytest.raises(TypeError, match="root must be a Node"):
            delete_tree("not a node")


# =============================================================================
# EDIT NODE VALUE TESTS
# =============================================================================

class TestEditNodeValue:
    """Tests for edit_node_value function."""
    
    def test_edit_root_value(self):
        """Test editing root value."""
        root = create_tree(10)
        edited = edit_node_value(root, "", 100)
        
        assert root.value == 100
        assert edited is root
    
    def test_edit_child_value(self):
        """Test editing child value."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        
        edit_node_value(root, "L", 50)
        
        assert root.left.value == 50
    
    def test_edit_deep_node_value(self):
        """Test editing deeply nested node."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "LR", 7)
        
        edit_node_value(root, "LR", 70)
        
        assert root.left.right.value == 70
    
    def test_edit_nonexistent_path(self):
        """Test editing non-existent node raises error."""
        root = create_tree(10)
        
        with pytest.raises(NodeNotFoundError):
            edit_node_value(root, "L", 50)
    
    def test_edit_preserves_children(self):
        """Test that editing preserves node's children."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "LL", 3)
        
        edit_node_value(root, "L", 50)
        
        assert root.left.value == 50
        assert root.left.left.value == 3


# =============================================================================
# GET SUBTREE BY PATH TESTS
# =============================================================================

class TestGetSubtreeByPath:
    """Tests for get_subtree_by_path function."""
    
    def test_get_root_subtree(self):
        """Test getting entire tree with empty path."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        
        subtree = get_subtree_by_path(root, "")
        
        assert subtree.value == 10
        assert subtree.left.value == 5
    
    def test_get_subtree_is_copy_by_default(self):
        """Test that returned subtree is a copy."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        
        subtree = get_subtree_by_path(root, "L")
        subtree.value = 999
        
        assert root.left.value == 5  # Original unchanged
    
    def test_get_subtree_no_copy(self):
        """Test getting subtree without copying."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        
        subtree = get_subtree_by_path(root, "L", copy=False)
        subtree.value = 999
        
        assert root.left.value == 999  # Original changed
    
    def test_get_subtree_nonexistent_path(self):
        """Test getting subtree at non-existent path."""
        root = create_tree(10)
        
        with pytest.raises(NodeNotFoundError):
            get_subtree_by_path(root, "L")
    
    def test_get_subtree_deep_path(self):
        """Test getting deeply nested subtree."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "LL", 3)
        add_node_by_path(root, "LLR", 4)
        
        subtree = get_subtree_by_path(root, "LL")
        
        assert subtree.value == 3
        assert subtree.right.value == 4


# =============================================================================
# UTILITY FUNCTION TESTS
# =============================================================================

class TestUtilityFunctions:
    """Tests for utility functions."""
    
    def test_get_node_count_empty(self):
        """Test node count for empty tree."""
        assert get_node_count(None) == 0
    
    def test_get_node_count_single(self):
        """Test node count for single node."""
        root = create_tree(10)
        assert get_node_count(root) == 1
    
    def test_get_node_count_multiple(self):
        """Test node count for tree with multiple nodes."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "R", 15)
        add_node_by_path(root, "LL", 3)
        
        assert get_node_count(root) == 4
    
    def test_get_tree_height_empty(self):
        """Test height of empty tree."""
        assert get_tree_height(None) == -1
    
    def test_get_tree_height_single(self):
        """Test height of single node tree."""
        root = create_tree(10)
        assert get_tree_height(root) == 0
    
    def test_get_tree_height_multiple(self):
        """Test height of tree with multiple levels."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "LL", 3)
        add_node_by_path(root, "LLL", 1)
        
        assert get_tree_height(root) == 3
    
    def test_find_path_to_value_root(self):
        """Test finding path to root value."""
        root = create_tree(10)
        assert find_path_to_value(root, 10) == ""
    
    def test_find_path_to_value_child(self):
        """Test finding path to child value."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "R", 15)
        
        assert find_path_to_value(root, 5) == "L"
        assert find_path_to_value(root, 15) == "R"
    
    def test_find_path_to_value_deep(self):
        """Test finding path to deeply nested value."""
        root = create_tree(10)
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "LR", 7)
        
        assert find_path_to_value(root, 7) == "LR"
    
    def test_find_path_to_value_not_found(self):
        """Test finding non-existent value."""
        root = create_tree(10)
        assert find_path_to_value(root, 999) is None
    
    def test_find_path_to_value_empty_tree(self):
        """Test finding value in empty tree."""
        assert find_path_to_value(None, 10) is None


# =============================================================================
# EDGE CASE TESTS
# =============================================================================

class TestEdgeCases:
    """Tests for edge cases."""
    
    def test_deep_tree_depth_6(self):
        """Test operations on tree with depth > 5."""
        root = create_tree(1)
        add_node_by_path(root, "L", 2)
        add_node_by_path(root, "LL", 3)
        add_node_by_path(root, "LLL", 4)
        add_node_by_path(root, "LLLL", 5)
        add_node_by_path(root, "LLLLL", 6)
        add_node_by_path(root, "LLLLLL", 7)  # Depth 6
        
        assert get_tree_height(root) == 6
        
        # Verify deep path access
        subtree = get_subtree_by_path(root, "LLLLLL", copy=False)
        assert subtree.value == 7
    
    def test_single_node_operations(self):
        """Test various operations on single-node tree."""
        root = create_tree(42)
        
        # Edit root
        edit_node_value(root, "", 100)
        assert root.value == 100
        
        # Get root subtree
        subtree = get_subtree_by_path(root, "")
        assert subtree.value == 100
        
        # Count and height
        assert get_node_count(root) == 1
        assert get_tree_height(root) == 0
    
    def test_mixed_path_operations(self):
        """Test complex sequence of operations."""
        root = create_tree(10)
        
        # Build tree
        add_node_by_path(root, "L", 5)
        add_node_by_path(root, "R", 15)
        add_node_by_path(root, "LL", 3)
        add_node_by_path(root, "LR", 7)
        add_node_by_path(root, "RL", 12)
        add_node_by_path(root, "RR", 20)
        
        assert get_node_count(root) == 7
        
        # Delete subtree
        delete_node_by_path(root, "L")
        assert get_node_count(root) == 4
        assert root.left is None
        
        # Add new subtree
        add_node_by_path(root, "L", 6)
        assert root.left.value == 6
    
    def test_path_with_all_directions(self):
        """Test paths using both L and R multiple times."""
        root = create_tree(1)
        add_node_by_path(root, "L", 2)
        add_node_by_path(root, "LR", 3)
        add_node_by_path(root, "LRL", 4)
        add_node_by_path(root, "LRLR", 5)
        add_node_by_path(root, "LRLRL", 6)
        
        assert find_path_to_value(root, 6) == "LRLRL"
        
        subtree = get_subtree_by_path(root, "LRL", copy=False)
        assert subtree.value == 4
        assert subtree.right.value == 5


# =============================================================================
# INTEGRATION TESTS
# =============================================================================

class TestIntegration:
    """Integration tests combining multiple operations."""
    
    def test_full_workflow(self):
        """Test complete workflow of tree operations."""
        # Create tree
        root = create_tree(50)
        
        # Add nodes
        add_node_by_path(root, "L", 25)
        add_node_by_path(root, "R", 75)
        add_node_by_path(root, "LL", 10)
        add_node_by_path(root, "LR", 30)
        add_node_by_path(root, "RL", 60)
        add_node_by_path(root, "RR", 90)
        
        # Verify structure
        assert get_node_count(root) == 7
        assert get_tree_height(root) == 2
        
        # Edit values
        edit_node_value(root, "LL", 12)
        assert find_path_to_value(root, 12) == "LL"
        
        # Get and verify subtree
        subtree = get_subtree_by_path(root, "L")
        assert subtree.value == 25
        assert subtree.left.value == 12
        assert subtree.right.value == 30
        
        # Delete subtree
        deleted = delete_node_by_path(root, "R")
        assert deleted.value == 75
        assert root.right is None
        
        # Final count
        assert get_node_count(root) == 4
