from typing import List

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        
        front = {beginWord}
        back = {endWord}
        word_len = len(beginWord)
        steps = 1  # Length counts words in the sequence, starting at 1
        
        while front and back:
            # Always expand the smaller set to minimize branching
            if len(front) > len(back):
                front, back = back, front
                
            next_front = set()
            for word in front:
                for i in range(word_len):
                    prefix, suffix = word[:i], word[i+1:]
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        if c == word[i]:
                            continue
                        candidate = prefix + c + suffix
                        
                        # Frontiers met -> shortest path found
                        if candidate in back:
                            return steps + 1
                            
                        if candidate in word_set:
                            next_front.add(candidate)
                            word_set.remove(candidate)
                            
            front = next_front
            steps += 1
            
        return 0