class TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children = {}
        self.is_end = False


class WordDictionary:
    def __init__(self) -> None:
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        n = len(word)

        def dfs(node: TrieNode, start: int) -> bool:
            for i in range(start, n):
                ch = word[i]
                if ch == ".":
                    return any(dfs(child, i + 1) for child in node.children.values())
                node = node.children.get(ch)
                if node is None:
                    return False
            return node.is_end

        return dfs(self.root, 0)