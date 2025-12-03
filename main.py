"""
Demo Python - Swap Two Numbers
This module contains a function to swap two numbers.
"""


def swap_numbers(a, b):
    """
    Swap two numbers using tuple unpacking.
    
    Args:
        a (int/float): First number
        b (int/float): Second number
    
    Returns:
        tuple: A tuple containing the swapped numbers (b, a)
    
    Example:
        >>> swap_numbers(5, 10)
        (10, 5)
    """
    return b, a


def swap_numbers_with_temp(a, b):
    """
    Swap two numbers using a temporary variable.
    
    Args:
        a (int/float): First number
        b (int/float): Second number
    
    Returns:
        tuple: A tuple containing the swapped numbers (b, a)
    
    Example:
        >>> swap_numbers_with_temp(5, 10)
        (10, 5)
    """
    temp = a
    a = b
    b = temp
    return a, b


def swap_numbers_arithmetic(a, b):
    """
    Swap two numbers using arithmetic operations (addition and subtraction).
    
    Args:
        a (int/float): First number
        b (int/float): Second number
    
    Returns:
        tuple: A tuple containing the swapped numbers (b, a)
    
    Example:
        >>> swap_numbers_arithmetic(5, 10)
        (10, 5)
    """
    a = a + b
    b = a - b
    a = a - b
    return a, b


if __name__ == "__main__":
    # Test the swap functions
    num1 = 5
    num2 = 10
    
    print(f"Original numbers: num1 = {num1}, num2 = {num2}\n")
    
    # Method 1: Using tuple unpacking
    result1 = swap_numbers(num1, num2)
    print(f"Method 1 (Tuple Unpacking): {result1}")
    
    # Method 2: Using temporary variable
    result2 = swap_numbers_with_temp(num1, num2)
    print(f"Method 2 (Temporary Variable): {result2}")
    
    # Method 3: Using arithmetic operations
    result3 = swap_numbers_arithmetic(num1, num2)
    print(f"Method 3 (Arithmetic Operations): {result3}")
