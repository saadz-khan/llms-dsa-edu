from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = {}
        self.freq = 0

class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.words = []

    def insert(self, word):
        self.words.append(word)
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
            node.freq += 1

    def remove(self, word):
        node = self.root
        for ch in word:
            node = node.children[ch]
            node.freq -= 1

    def get_max_common_prefix_length(self, k):
        # Use DFS to find max prefix length that appears in >= k words
        def dfs(node, depth):
            max_len = depth if node.freq >= k else 0
            for child in node.children.values():
                max_len = max(max_len, dfs(child, depth + 1))
            return max_len

        return dfs(self.root, 0)

class Solution:
    def longestCommonPrefix(self, words, k):
        n = len(words)
        if k > n - 1:
            return [0] * n

        trie = Trie()
        for word in words:
            trie.insert(word)

        answer = []
        for i in range(n):
            trie.remove(words[i])
            if n - 1 >= k:
                answer.append(trie.get_max_common_prefix_length(k))
            else:
                answer.append(0)
            trie.insert(words[i])
        return answer
