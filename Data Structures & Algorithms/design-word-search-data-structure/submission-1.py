class TrieNode:
    def __init__(self):
        self.children = dict() #Map letter to TrieNode
        self.end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        current_node = self.root
        for char in word:
            if char not in current_node.children:
                current_node.children[char] = TrieNode()
            current_node = current_node.children[char]
        current_node.end = True

    def search(self, word: str) -> bool:
        max_index = len(word) - 1
        
        def dfs(root, index):
            if index > max_index:
                return root.end
            if not root.children:
                return False
            
            valid = False 
            if word[index] == ".":
                for child in root.children.values():
                        if dfs(child, index + 1) == True:
                            valid = True
            
            elif word[index] in root.children:
                if dfs(root.children[word[index]], index + 1) == True:
                    valid = True
            
            return valid

        current_node = self.root
        return dfs(current_node, 0)
