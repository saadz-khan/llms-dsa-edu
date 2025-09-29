class Solution(object):
    def generateString(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str
        """
        n, m = len(str1), len(str2)
        word = ['a'] * (n + m - 1)  # Initialize the word with 'a' everywhere
        
        for i in range(n):
            if str1[i] == 'T':
                # If 'T', the substring starting at i should match str2
                for j in range(m):
                    if word[i + j] == 'a':
                        word[i + j] = str2[j]
                    elif word[i + j] != str2[j]:
                        return ""  # Contradiction, so return empty string
            elif str1[i] == 'F':
                # If 'F', the substring starting at i should not match str2
                for j in range(m):
                    if word[i + j] == 'a':
                        word[i + j] = 'a'  # Continue with 'a' to avoid matching str2
                    elif word[i + j] == str2[j]:
                        return ""  # Contradiction, so return empty string
        
        # After filling the word, check if it has been correctly formed
        return ''.join(word)
