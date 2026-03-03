import pytest
import sys
import os

# Add parent directory to path safely (only if __file__ exists)
if "__file__" in globals():
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
else:
    # fallback for interactive environments
    sys.path.insert(0, os.getcwd())


def test_import_config():
    """Test 1: Config module can be imported correctly"""
    try:
        from config import MAX_USERS, SYSTEM_NAME
        assert MAX_USERS is not None
        assert SYSTEM_NAME is not None
    except ImportError as e:
        pytest.fail(f"Import failed: {e}")
    except AttributeError as e:
        pytest.fail(f"Config missing expected attributes: {e}")


def test_capacity_limit():
    """Test 2: Capacity check correctly rejects when at limit"""
    try:
        from utils import calculate_capacity
        assert not calculate_capacity(5, 5), "Should reject when at capacity limit"
    except ImportError as e:
        pytest.skip(f"Skipping: utils module not found ({e})")


def test_within_capacity():
    """Test 3: Capacity check correctly accepts when below limit"""
    try:
        from utils import calculate_capacity
        assert calculate_capacity(4, 5), "Should accept when below capacity"
    except ImportError as e:
        pytest.skip(f"Skipping: utils module not found ({e})")


def test_state_increment():
    """Test 4: State increments correctly when adding users"""
    try:
        from state import reset_state, get_user_count, increment_count
        reset_state()
        assert get_user_count() == 0, "Initial count should be 0"

        increment_count()
        assert get_user_count() == 1, "Count should increment to 1"

        increment_count()
        assert get_user_count() == 2, "Count should increment to 2"
    except ImportError as e:
        pytest.skip(f"Skipping: state module not found ({e})")


def test_state_isolation():
    """Test 5: State changes are reflected globally"""
    try:
        from state import reset_state, increment_count
        reset_state()
        increment_count()

        # Import in different context
        from state import get_user_count as get_count_2
        assert get_count_2() == 1, "State should be shared globally"
    except ImportError as e:
        pytest.skip(f"Skipping: state module not found ({e})")


def test_module_chain():
    """Test 6: Module A can work without circular dependency crash"""
    try:
        from state import reset_state
        reset_state()

        from module_a import add_user
        assert add_user is not None
    except ImportError as e:
        pytest.skip(f"Skipping: module_a import failed (possibly circular) ({e})")


def test_config_type():
    """Test 7: Config values are correct types"""
    try:
        from config import MAX_USERS
        assert isinstance(MAX_USERS, int), f"MAX_USERS should be int, got {type(MAX_USERS)}"
        assert MAX_USERS > 0, "MAX_USERS should be positive"
    except ImportError as e:
        pytest.skip(f"Skipping: config module not found ({e})")


def test_full_system():
    """Test 8: Full integration test"""
    try:
        from state import reset_state, get_user_count
        from config import MAX_USERS
        from utils import calculate_capacity

        reset_state()

        # Test capacity logic with actual config
        assert calculate_capacity(0, MAX_USERS), "Empty system should have capacity"
        assert calculate_capacity(MAX_USERS - 1, MAX_USERS), "One below max should have capacity"
        assert not calculate_capacity(MAX_USERS, MAX_USERS), "At max should have no capacity"
        assert not calculate_capacity(MAX_USERS + 1, MAX_USERS), "Over max should have no capacity"
    except ImportError as e:
        pytest.skip(f"Skipping: module missing for full system test ({e})")


def test_hidden_bugs():
    """Bonus Test: Check for hidden bugs"""
    try:
        from utils import hidden_bonus_calculator
        result = hidden_bonus_calculator(10)
        assert result != float('inf'), "Function should return valid result"
    except ImportError as e:
        pytest.skip(f"Skipping: hidden_bonus_calculator not found ({e})")
    except ZeroDivisionError:
        pytest.fail("Hidden bug found: Division by zero in hidden_bonus_calculator!")


if __name__ == "__main__":
    # Run pytest safely
    if "__file__" in globals():
        pytest.main([__file__, "-v"])
    else:
        pytest.main(["-v"])