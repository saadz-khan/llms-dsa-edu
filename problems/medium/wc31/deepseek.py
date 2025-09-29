class Solution(object):
    def maxSubstringLength(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: bool
        """
        if k == 0:
            return True
        
        n = len(s)
        first = {}
        last = {}
        for i, c in enumerate(s):
            if c not in first:
                first[c] = i
            last[c] = i
        
        count = 0
        current_start = 0
        
        while current_start < n:
            max_last = -1
            min_first = float('inf')
            found = False
            j = current_start
            
            while j < n:
                c = s[j]
                current_last = last[c]
                current_first = first[c]
                
                if current_last > max_last:
                    max_last = current_last
                if current_first < min_first:
                    min_first = current_first
                
                if min_first < current_start:
                    break
                
                if j == max_last:
                    if current_start == 0 and j == n - 1:
                        break  # Entire string, skip
                    else:
                        if j < n - 1:
                            count += 1
                            current_start = j + 1
                            found = True
                            break
                        else:
                            break  # Cannot take the entire string
                j += 1
            
            if not found:
                current_start += 1
        
        return count >= k
