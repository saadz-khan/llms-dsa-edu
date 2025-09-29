from collections import defaultdict


class Node:
    def __init__(self):
        self.children = {}
        self.count = 0


class Solution(object):
    def longestCommonPrefix(self, words, k):
        root = Node()
        depth_nodes = defaultdict(list)
        max_depth = 0
        
        # Build the trie and populate depth_nodes
        for word in words:
            current = root
            current_depth = 0
            for c in word:
                current_depth += 1
                if c not in current.children:
                    current.children[c] = Node()
                current = current.children[c]
                current.count += 1
                depth_nodes[current_depth].append(current)
                if current_depth > max_depth:
                    max_depth = current_depth
        
        answer = []
        n = len(words)
        for word in words:
            if n - 1 < k:
                answer.append(0)
                continue
            
            path = []
            current = root
            valid = True
            for c in word:
                if c not in current.children:
                    valid = False
                    break
                current = current.children[c]
                path.append(current)
            
            if not valid:
                # Word has a unique path not present in others; no impact
                # Proceed to find max depth as usual
                pass
            
            # Decrement the counts for the current word's path
            for node in path:
                node.count -= 1
            
            # Find the maximum depth with count >= k
            current_max = 0
            for d in range(max_depth, 0, -1):
                if d not in depth_nodes:
                    continue
                for node in depth_nodes[d]:
                    if node.count >= k:
                        current_max = d
                        break
                if current_max != 0:
                    break
            
            answer.append(current_max)
            
            # Restore the counts
            for node in path:
                node.count += 1
        
        return answer