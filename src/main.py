def calculate_seasonal_price(product_name, date_str):
    """
    Calculate seasonal price for a product based on the date.
    
    Args:
        product_name (str): Name of the product
        date_str (str): Date in mm/dd format
    
    Returns:
        str: Formatted message with price or error message
    """
    # Product base prices
    products = {
        "Emerald": 125,
        "Pearl": 187,
        "Gold": 262,
        "Sapphire": 112,
        "Rose": 75
    }
    
    # Check if product exists
    if product_name not in products:
        return "Welcome to seasonal collections. Not available in our collection. Please try another product."
    
    # Validate and parse date (strict mm/dd format)
    try:
        parts = date_str.split('/')
        if len(parts) != 2:
            return "Welcome to seasonal collections. Enter a valid date."
        
        month_str = parts[0]
        day_str = parts[1]
        
        # Validate format: must be exactly 2 digits each
        if len(month_str) != 2 or len(day_str) != 2:
            return "Welcome to seasonal collections. Enter a valid date."
        
        # Check if both are numeric
        if not month_str.isdigit() or not day_str.isdigit():
            return "Welcome to seasonal collections. Enter a valid date."
        
        month = int(month_str)
        day = int(day_str)
        
        # Validate month (01-12)
        if month < 1 or month > 12:
            return "Welcome to seasonal collections. Enter a valid date."
        
        # Validate day (01-31)
        if day < 1 or day > 31:
            return "Welcome to seasonal collections. Enter a valid date."
        
    except (ValueError, IndexError):
        return "Welcome to seasonal collections. Enter a valid date."
    
    # Determine season
    # Peak season: Oct (10), Nov (11), Dec (12), Jan (01), Feb (02), Mar (03) → 50% profit
    # Off-season: Apr (04) to Sep (09) → 25% profit
    if month in [10, 11, 12, 1, 2, 3]:
        # Peak season: 50% profit margin
        profit_margin = 1.5
    else:
        # Off-season: 25% profit margin
        profit_margin = 1.25
    
    # Calculate price
    base_price = products[product_name]
    final_price = base_price * profit_margin
    
    return f"Welcome to seasonal collections. The product price is: ${final_price}"

