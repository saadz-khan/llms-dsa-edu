class Solution:
    def findValidPair(self, s: str) -> str:
        # Step 1: Count the frequency of each digit in the string
        digit_count = {}
        for digit in s:
            digit_count[digit] = digit_count.get(digit, 0) + 1
        
        # Step 2: Traverse the string to find the first valid pair
        for i in range(len(s) - 1):
            first_digit = s[i]
            second_digit = s[i+1]
            
            # Check if the digits are different
            if first_digit != second_digit:
                # Convert digits to integers for comparison with their counts
                first_val = int(first_digit)
                second_val = int(second_digit)
                
                # Check if each digit appears exactly as many times as its numeric value
                if digit_count[first_digit] == first_val and digit_count[second_digit] == second_val:
                    return first_digit + second_digit
        
        # If no valid pair is found, return an empty string
        return ""