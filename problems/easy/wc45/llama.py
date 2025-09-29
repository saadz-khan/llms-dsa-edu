class Solution:
    def findValidPair(self, s: str) -> str:
        # Initialize a dictionary to store the frequency of each digit
        freq = {}
        
        # Iterate over the string to store the frequency of each digit
        for digit in s:
            if digit in freq:
                freq[digit] += 1
            else:
                freq[digit] = 1
        
        # Iterate over the string to find the first valid pair
        for i in range(len(s) - 1):
            if s[i] != s[i + 1] and freq[s[i]] == int(s[i]) and freq[s[i + 1]] == int(s[i + 1]):
                return s[i:i + 2]
        
        # Return an empty string if no valid pair exists
        return ""
