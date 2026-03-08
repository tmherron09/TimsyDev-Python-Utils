"""
Sample test file to verify the test setup works correctly.
"""
import pytest


def test_imports():
    """Test that we can import the main package."""
    try:
        import timsy_utils
        assert timsy_utils is not None
    except ImportError:
        pytest.fail("Failed to import timsy_utils package")


def test_basic_math():
    """Basic test to ensure pytest is working."""
    assert 1 + 1 == 2


def test_string_operations():
    """Test string operations."""
    test_string = "timsy_utils"
    assert test_string.startswith("timsy")
    assert "utils" in test_string


class TestSample:
    """Sample test class to demonstrate class-based tests."""

    def test_class_method(self):
        """Test within a class."""
        assert True

    def test_list_operations(self):
        """Test list operations."""
        test_list = [1, 2, 3, 4, 5]
        assert len(test_list) == 5
        assert 3 in test_list


@pytest.mark.parametrize("input_value,expected", [
    (1, 2),
    (2, 4),
    (3, 6),
])
def test_parametrized(input_value, expected):
    """Test parametrized test functionality."""
    assert input_value * 2 == expected

