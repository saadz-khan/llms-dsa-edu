class Solution(object):
    def longestCommonPrefix(self, words, k):
        """
        :type words: List[str]
        :type k: int
        :rtype: List[int]
        """
        root = TrieNode()
        self.buildTrie(root, words)


        n = len(words)
        answer = [0] * n


        for i in range(n):
            word = words[i]
            node = root
            self.removeWordFromTrie(node, word)


            longest_prefix = 0
            node = root
            for j in range(len(word)):
                char = word[j]
                if char in node.children:
                    node = node.children[char]
                    if node.count >= k:
                        longest_prefix += 1
                else:
                    break


            answer[i] = longest_prefix


            node = root
            self.addWordToTrie(node, word)


        return answer


    def buildTrie(self, node, words):
        for word in words:
            self.addWordToTrie(node, word)


    def addWordToTrie(self, node, word):
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            node.count += 1


    def removeWordFromTrie(self, node, word):
        for char in word:
            node = node.children[char]
            node.count -= 1

class TrieNode:
    def __init__(self):
        self.children = {}
        self.count = 0