class TrieNode:
    def __init__(self):
        self.children = dict() #-> That specific letter child node maps to its own children
        self.end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        current_char = self.root
        for char in word.lower():
            if not current_char.children.get(char):
                current_char.children[char] = TrieNode()
            current_char = current_char.children[char]
        current_char.end = True

    def search(self, word: str) -> bool:
        current_char = self.root
        for char in word.lower():
            if not current_char.children.get(char):
                return False
            current_char = current_char.children[char]
        
        return current_char.end

    def startsWith(self, prefix: str) -> bool:
        current_char = self.root
        for char in prefix.lower():
            if not current_char.children.get(char):
                return False
            current_char = current_char.children[char]
        return True


        