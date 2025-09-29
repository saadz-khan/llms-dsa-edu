class Solution(object):
    def KMP_search(self, text, pattern):
        """
        Helper function to perform KMP search for all occurrences of pattern in text.
        Returns the list of starting indices of each match.
        """
        # Create the prefix function (pi table)
        pi = [0] * len(pattern)
        j = 0  # length of the previous longest prefix suffix

        # Preprocess the pattern to create the prefix table
        for i in range(1, len(pattern)):
            while j > 0 and pattern[i] != pattern[j]:
                j = pi[j - 1]
            if pattern[i] == pattern[j]:
                j += 1
                pi[i] = j

        # Perform the search in the text
        matches = []
        j = 0  # index for pattern
        for i in range(len(text)):
            while j > 0 and text[i] != pattern[j]:
                j = pi[j - 1]
            if text[i] == pattern[j]:
                j += 1
            if j == len(pattern):
                matches.append(i - j + 1)
                j = pi[j - 1]
        
        return matches

    def shortestMatchingSubstring(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: int
        """
        # Split the pattern into three parts: before '*', middle (between the stars), and after '*'
        before_star, middle_star, after_star = p.split('*', 2)

        # Case 1: Handle edge case where both stars are empty, meaning the entire string should match
        if not before_star and not after_star:
            return 0  # An empty substring is the shortest match

        min_len = float('inf')

        # Case 2: Find all occurrences of 'before_star' in s using KMP
        before_matches = self.KMP_search(s, before_star)
        if not before_matches:
            return -1
        
        # Case 3: For each match of 'before_star', find all occurrences of 'after_star' after it
        for start_idx in before_matches:
            after_matches = self.KMP_search(s[start_idx + len(before_star):], after_star)
            if not after_matches:
                continue

            # Case 4: Check if 'middle_star' can fit between 'before_star' and 'after_star'
            for end_idx in after_matches:
                # Adjust the end index to account for the starting position of the substring
                end_idx += start_idx + len(before_star)
                middle_substring = s[start_idx + len(before_star):end_idx]

                # Check if middle_star exists in the substring
                if middle_star and middle_star not in middle_substring:
                    continue

                # Calculate the length of the valid matching substring
                current_len = end_idx + len(after_star) - start_idx
                min_len = min(min_len, current_len)
        
        return min_len if min_len != float('inf') else -1
