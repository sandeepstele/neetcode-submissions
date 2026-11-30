class WordDictionary:

    def __init__(self):
        self.children = {}
        self.is_word = False

    def addWord(self, word: str) -> None:
        node = self

        for ch in word:
            if ch not in node.children:
                node.children[ch] = WordDictionary()
            node = node.children[ch]

        node.is_word = True

    def search(self, word: str) -> bool:
        def dfs(index, node):
            # Reached the end of the search word
            if index == len(word):
                return node.is_word

            ch = word[index]

            if ch == ".":
                # Try every possible next character
                for child in node.children.values():
                    if dfs(index + 1, child):
                        return True
                return False

            # For a normal character, follow only that child
            if ch not in node.children:
                return False

            return dfs(index + 1, node.children[ch])

        return dfs(0, self)