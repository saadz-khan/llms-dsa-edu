class Solution:
    def minCostGoodCaption(self, caption: str) -> str:
        n = len(caption)

        # If the string length is less than 3, it's impossible to form a good caption
        if n < 3:
            return ""

        caption = list(caption)  # Convert to list for mutable operations

        i = 0
        while i < n:
            char = caption[i]
            j = i
            # Find the length of the current group of consecutive characters
            while j < n and caption[j] == char:
                j += 1

            group_length = j - i
            if group_length < 3:
                # If a group has fewer than 3 characters, we need to try to expand it
                if i > 0 and caption[i - 1] == char:
                    # Try to expand this group to the left (merge with the previous group)
                    needed = 3 - group_length
                    for k in range(i - 1, max(i - 1 - needed, -1), -1):
                        caption[k] = char
                elif j < n and caption[j] == char:
                    # Try to expand this group to the right (merge with the next group)
                    needed = 3 - group_length
                    for k in range(j, min(j + needed, n)):
                        caption[k] = char
                else:
                    return ""  # No way to expand or merge, so return an empty string

            i = j  # Move to the next group

        return ''.join(caption)
