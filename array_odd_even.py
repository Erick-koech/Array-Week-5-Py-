import random


def create_random_array(size: int, min_val: int, max_val: int) -> list:
    """
    Create an array of random integers
    
    Args:
        size: Number of elements
        min_val: Minimum value (inclusive)
        max_val: Maximum value (inclusive)
    
    Returns:
        List of random integers
    """
    return [random.randint(min_val, max_val) for _ in range(size)]


def separate_odd_even(numbers: list) -> tuple:
    """
    Separate array into odd and even arrays
    
    Args:
        numbers: List of integers
    
    Returns:
        Tuple of (odd_array, even_array)
    """
    odd_array = [num for num in numbers if num % 2 != 0]
    even_array = [num for num in numbers if num % 2 == 0]
    return odd_array, even_array


def display_array(array: list, label: str):
    """Display array with label"""
    print(f"\n{label}:")
    print(f"Elements: {array}")
    print(f"Count: {len(array)}")
    print(f"Sum: {sum(array)}")
    if array:
        print(f"Average: {sum(array)/len(array):.2f}")


def main():
    """Main program"""
    print("="*60)
    print("ARRAY ODD/EVEN SEPARATOR")
    print("="*60)
    
    # Create array of 20 integers between 1 and 100
    SIZE = 20
    MIN_VALUE = 1
    MAX_VALUE = 100
    
    numbers = create_random_array(SIZE, MIN_VALUE, MAX_VALUE)
    
    # Display original array
    display_array(numbers, "Original Array (20 integers between 1-100)")
    
    # Separate into odd and even arrays
    odd_numbers, even_numbers = separate_odd_even(numbers)
    
    # Display results
    print("\n" + "="*60)
    print("SEPARATED ARRAYS")
    print("="*60)
    
    display_array(odd_numbers, "Odd Numbers")
    display_array(even_numbers, "Even Numbers")
    
    # Verification
    print("\n" + "="*60)
    print("VERIFICATION")
    print("="*60)
    print(f"Original array size: {len(numbers)}")
    print(f"Odd array size: {len(odd_numbers)}")
    print(f"Even array size: {len(even_numbers)}")
    print(f"Sum of separated arrays: {len(odd_numbers) + len(even_numbers)}")
    print(f"Match: {len(numbers) == len(odd_numbers) + len(even_numbers)}")
    print("="*60)


if __name__ == "__main__":
    main()
