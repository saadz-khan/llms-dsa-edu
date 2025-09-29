class Solution:
    def findValidPair(self, s: str) -> str:
        # Precompute the frequency of each digit in the string
        freq = defaultdict(int)
        for digit in s:
            freq[digit] += 1
        
        # Iterate through the string to find the first valid adjacent pair
        for i in range(len(s) - 1):
            first_digit = s[i]
            second_digit = s[i + 1]
            
            # Check if the digits are different and satisfy the frequency condition
            if (first_digit != second_digit and 
                freq[first_digit] == int(first_digit) and 
                freq[second_digit] == int(second_digit)):
                return first_digit + second_digit
        
        # If no valid pair found, return empty string
        return ""
