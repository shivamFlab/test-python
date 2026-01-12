import pytest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from main import calculate_seasonal_price


def test_all_peak_season_months():
    """Test all peak season months (Oct, Nov, Dec, Jan, Feb, Mar)"""
    product = "Emerald"
    base_price = 125
    expected_price = base_price * 1.5
    
    peak_months = ["10/15", "11/15", "12/15", "01/15", "02/15", "03/15"]
    for date in peak_months:
        result = calculate_seasonal_price(product, date)
        assert result == f"Welcome to seasonal collections. The product price is: ${expected_price}"


def test_all_off_season_months():
    """Test all off-season months (Apr, May, Jun, Jul, Aug, Sep)"""
    product = "Pearl"
    base_price = 187
    expected_price = base_price * 1.25
    
    off_season_months = ["04/15", "05/15", "06/15", "07/15", "08/15", "09/15"]
    for date in off_season_months:
        result = calculate_seasonal_price(product, date)
        assert result == f"Welcome to seasonal collections. The product price is: ${expected_price}"


def test_all_products():
    """Test all valid products"""
    products = {
        "Emerald": 125,
        "Pearl": 187,
        "Gold": 262,
        "Sapphire": 112,
        "Rose": 75
    }
    
    # Test peak season
    for product, base_price in products.items():
        result = calculate_seasonal_price(product, "01/15")
        expected_price = base_price * 1.5
        assert result == f"Welcome to seasonal collections. The product price is: ${expected_price}"
    
    # Test off-season
    for product, base_price in products.items():
        result = calculate_seasonal_price(product, "06/15")
        expected_price = base_price * 1.25
        assert result == f"Welcome to seasonal collections. The product price is: ${expected_price}"


def test_invalid_date_formats():
    """Test various invalid date formats"""
    invalid_dates = [
        "13/15",  # Invalid month
        "00/15",  # Invalid month
        "01/32",  # Invalid day
        "01/00",  # Invalid day
        "1/15",   # Missing leading zero
        "01/1",   # Missing leading zero
        "abc/15", # Non-numeric month
        "01/abc", # Non-numeric day
        "01-15",  # Wrong separator
        "0115",   # No separator
        "",       # Empty string
    ]
    
    for date in invalid_dates:
        result = calculate_seasonal_price("Emerald", date)
        assert result == "Welcome to seasonal collections. Enter a valid date."


def test_case_sensitivity():
    """Test product name case sensitivity"""
    # Assuming case-sensitive matching
    result = calculate_seasonal_price("emerald", "01/15")
    assert result == "Welcome to seasonal collections. Not available in our collection. Please try another product."
    
    result = calculate_seasonal_price("EMERALD", "01/15")
    assert result == "Welcome to seasonal collections. Not available in our collection. Please try another product."


def test_edge_case_dates():
    """Test edge case dates"""
    # Valid edge cases
    result = calculate_seasonal_price("Rose", "01/01")
    assert "Welcome to seasonal collections. The product price is:" in result
    
    result = calculate_seasonal_price("Rose", "12/31")
    assert "Welcome to seasonal collections. The product price is:" in result
    
    # Invalid edge cases
    result = calculate_seasonal_price("Rose", "12/32")
    assert result == "Welcome to seasonal collections. Enter a valid date."

