class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = None


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, word, value):
        if not isinstance(word, str):
            raise ValueError("Слово має бути рядком")
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.value = value

    def collect_words(self, node=None, prefix="", result=None):
        if result is None:
            result = []
        if node is None:
            node = self.root
        if node.value is not None:
            result.append(prefix)
        for char, child in node.children.items():
            self.collect_words(child, prefix + char, result)
        return result

    def get_node(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node
