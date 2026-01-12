import pytest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from main import calculate_seasonal_price


def test_peak_season_january():
    """Test peak season pricing in January"""
    result = calculate_seasonal_price("Emerald", "01/15")
    assert result == "Welcome to seasonal collections. The product price is: $187.5"


def test_off_season_july():
    """Test off-season pricing in July"""
    result = calculate_seasonal_price("Pearl", "07/20")
    assert result == "Welcome to seasonal collections. The product price is: $233.75"


def test_off_season_april():
    """Test off-season pricing in April"""
    result = calculate_seasonal_price("Sapphire", "04/10")
    assert result == "Welcome to seasonal collections. The product price is: $140.0"


def test_invalid_product():
    """Test invalid product name"""
    result = calculate_seasonal_price("Diamond", "01/15")
    assert result == "Welcome to seasonal collections. Not available in our collection. Please try another product."


def test_invalid_date():
    """Test invalid date format"""
    result = calculate_seasonal_price("Rose", "13/32")
    assert result == "Welcome to seasonal collections. Enter a valid date."


def test_peak_season_october():
    """Test peak season pricing in October"""
    result = calculate_seasonal_price("Gold", "10/01")
    expected_price = 262 * 1.5
    assert result == f"Welcome to seasonal collections. The product price is: ${expected_price}"


def test_off_season_may():
    """Test off-season pricing in May"""
    result = calculate_seasonal_price("Rose", "05/15")
    expected_price = 75 * 1.25
    assert result == f"Welcome to seasonal collections. The product price is: ${expected_price}"

