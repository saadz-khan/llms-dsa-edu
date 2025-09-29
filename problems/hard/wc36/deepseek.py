class Solution(object):
    def shortestMatchingSubstring(self, s, p):
        parts = p.split('*')
        if len(parts) != 3:
            return -1
        A, B, C = parts
        len_A, len_B, len_C = len(A), len(B), len(C)
        len_s = len(s)
        
        def kmp_search(text, pattern):
            if not pattern:
                return []
            n = len(text)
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
            i = j = 0
            starts = []
            while i < n:
                if pattern[j] == text[i]:
                    i += 1
                    j += 1
                if j == m:
                    starts.append(i - j)
                    j = lps[j - 1]
                elif i < n and pattern[j] != text[i]:
                    if j != 0:
                        j = lps[j - 1]
                    else:
                        i += 1
            return starts
        
        def first_ge(arr, target):
            left, right = 0, len(arr)
            while left < right:
                mid = (left + right) // 2
                if arr[mid] >= target:
                    right = mid
                else:
                    left = mid + 1
            return arr[left] if left < len(arr) else None
        
        A_starts = kmp_search(s, A) if A else [0]
        B_starts = kmp_search(s, B) if B else []
        C_starts = kmp_search(s, C) if C else []
        
        if not A and not B and not C:
            return 0
        
        min_len = float('inf')
        
        if not A:
            if not B:
                if not C:
                    return 0
                if C_starts:
                    return len_C
                return -1
            else:
                B_starts.sort()
                C_starts.sort()
                for start_b in B_starts:
                    target_c = start_b + len_B
                    start_c = first_ge(C_starts, target_c)
                    if start_c is not None:
                        current_len = start_c + len_C - start_b
                        min_len = min(min_len, current_len)
                if not C:
                    if B_starts:
                        min_len = min(min_len, len_B)
                if min_len == float('inf'):
                    return -1
                return min_len
        
        if not B:
            A_starts.sort()
            C_starts.sort()
            for start_a in A_starts:
                target_c = start_a + len_A
                start_c = first_ge(C_starts, target_c)
                if start_c is not None:
                    current_len = start_c + len_C - start_a
                    min_len = min(min_len, current_len)
            if not C:
                if A_starts:
                    return len_A
                else:
                    return -1
            else:
                return min_len if min_len != float('inf') else -1
        
        if not C:
            A_starts.sort()
            B_starts.sort()
            for start_a in A_starts:
                target_b = start_a + len_A
                start_b = first_ge(B_starts, target_b)
                if start_b is not None:
                    current_len = start_b + len_B - start_a
                    min_len = min(min_len, current_len)
            return min_len if min_len != float('inf') else -1
        
        A_starts.sort()
        B_starts.sort()
        C_starts.sort()
        
        for start_a in A_starts:
            target_b = start_a + len_A
            start_b = first_ge(B_starts, target_b)
            if start_b is not None:
                target_c = start_b + len_B
                start_c = first_ge(C_starts, target_c)
                if start_c is not None:
                    current_len = start_c + len_C - start_a
                    min_len = min(min_len, current_len)
        
        return min_len if min_len != float('inf') else -1
