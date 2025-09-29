class Solution(object):
    def shortestMatchingSubstring(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: int
        """
        # Split the pattern at wildcard characters
        parts = p.split('*')
        if len(parts) != 3:  # Ensure we have exactly 2 wildcards
            return -1
        
        prefix, middle, suffix = parts
        
        # Handle special case: pattern "**" matches empty string
        if prefix == '' and middle == '' and suffix == '':
            return 0
        
        # Use KMP to find all occurrences of each segment
        prefix_positions = self.kmp_search(s, prefix) if prefix else [i for i in range(len(s) + 1)]
        middle_positions = self.kmp_search(s, middle) if middle else [i for i in range(len(s) + 1)]
        suffix_positions = self.kmp_search(s, suffix) if suffix else [i for i in range(len(s) + 1)]
        
        # Find the shortest valid substring
        min_length = float('inf')
        
        # For each valid prefix position
        for p_start in prefix_positions:
            p_end = p_start + len(prefix)
            
            # Find valid suffix positions that come after the prefix
            valid_suffixes = [s_start for s_start in suffix_positions if s_start >= p_end]
            if not valid_suffixes and suffix:
                continue
                
            # For each valid suffix position
            for s_start in valid_suffixes:
                s_end = s_start + len(suffix)
                
                # If middle is empty or exists between prefix and suffix
                if not middle:
                    min_length = min(min_length, s_end - p_start)
                    break  # Since we want the shortest, we can break once we find a valid match
                else:
                    # Find middle positions between prefix end and suffix start
                    valid_middles = [m_start for m_start in middle_positions 
                                     if m_start >= p_end and m_start + len(middle) <= s_start]
                    
                    if valid_middles:
                        min_length = min(min_length, s_end - p_start)
                        break  # Since we want the shortest, we can break once we find a valid match
        
        return min_length if min_length != float('inf') else -1
    
    def compute_lps(self, pattern):
        """Compute the Longest Proper Prefix which is also Suffix array for KMP"""
        m = len(pattern)
        lps = [0] * m
        
        length = 0
        i = 1
        
        while i < m:
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        
        return lps
    
    def kmp_search(self, text, pattern):
        """Find all occurrences of pattern in text using KMP algorithm"""
        if not pattern:
            return [i for i in range(len(text) + 1)]
            
        positions = []
        n, m = len(text), len(pattern)
        
        # Compute LPS array
        lps = self.compute_lps(pattern)
        
        i = 0  # index for text
        j = 0  # index for pattern
        
        while i < n:
            if pattern[j] == text[i]:
                i += 1
                j += 1
            
            if j == m:
                positions.append(i - j)
                j = lps[j - 1]
            elif i < n and pattern[j] != text[i]:
                if j != 0:
                    j = lps[j - 1]
                else:
                    i += 1
        
        return positions