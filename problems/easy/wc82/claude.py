def maxProduct(self, n):
    digits = [int(digit) for digit in str(n)]
    
    # Find the largest digit
    largest = 0
    for digit in digits:
        largest = max(largest, digit)
    
    # Find the second largest digit
    second_largest = 0
    found_largest = False
    for digit in digits:
        if digit == largest and not found_largest:
            found_largest = True
        elif digit > second_largest:
            second_largest = digit
    
    return largest * second_largest