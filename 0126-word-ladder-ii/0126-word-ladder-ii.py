from collections import defaultdict, deque
from typing import List

class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        word_set = set(wordList)
        if endWord not in word_set:
            return []
        
        # Step 1: BFS to build reverse adjacency graph (child -> list of parents on shortest paths)
        parents = defaultdict(list)
        current_level = {beginWord}
        word_set.discard(beginWord)
        found = False
        word_len = len(beginWord)
        
        while current_level and not found:
            next_level = set()
            for word in current_level:
                for i in range(word_len):
                    prefix, suffix = word[:i], word[i+1:]
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        if c == word[i]:
                            continue
                        candidate = prefix + c + suffix
                        if candidate in word_set:
                            if candidate == endWord:
                                found = True
                            next_level.add(candidate)
                            parents[candidate].append(word)
            
            # Remove all words visited in next_level AFTER finishing current_level
            # so multiple parents at the same depth can reach the same child
            word_set -= next_level
            current_level = next_level

        if not found:
            return []

        # Step 2: Backtrack from endWord to beginWord to avoid dead ends
        res = []
        path = [endWord]

        def backtrack(word: str) -> None:
            if word == beginWord:
                res.append(path[::-1])
                return
            for parent in parents[word]:
                path.append(parent)
                backtrack(parent)
                path.pop()

        backtrack(endWord)
        return res