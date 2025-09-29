class Solution(object):
    def generateString(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str
        """
        n, m = len(str1), len(str2)
        
        # Create a list to track positions fixed by 'T' constraints
        fixed = [False] * (n + m - 1)
        # Initialize result with all 'a's
        result = ['a'] * (n + m - 1)
        
        # First process all 'T' constraints
        for i in range(n):
            if str1[i] == 'T':
                for j in range(m):
                    idx = i + j
                    if fixed[idx] and result[idx] != str2[j]:
                        return ""  # Conflict between 'T' constraints
                    result[idx] = str2[j]
                    fixed[idx] = True  # Fixed by 'T' constraint
        
        # Next process all 'F' constraints
        for i in range(n):
            if str1[i] == 'F':
                # Check if the substring at i matches str2
                is_match = True
                for j in range(m):
                    if result[i + j] != str2[j]:
                        is_match = False
                        break
                
                if is_match:
                    # Need to change at least one character
                    modified = False
                    for j in range(m):
                        idx = i + j
                        if not fixed[idx]:
                            # Change to lexicographically smallest different char
                            result[idx] = 'b' if str2[j] == 'a' else 'a'
                            modified = True
                            break
                    
                    if not modified:
                        return ""  # Cannot satisfy 'F' constraint
        
        return ''.join(result)