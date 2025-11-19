import unittest

from textnode import TextNode, TextType
from text_to_html import split_nodes_delimiter

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD )
        node2 = TextNode("This is a text node", TextType.BOLD )
        self.assertEqual(node, node2)
    def test_eq2(self):
        node = TextNode("This is a text node", TextType.BOLD )
        node2 = TextNode("This is a text node", TextType.ITALIC )
        self.assertNotEqual(node, node2)
    def test_init_url(self):
        node = TextNode("This is a text node", TextType.BOLD )
        self.assertEqual(node.url, None)
    def test_split_nodes_delimiter(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(3,len(new_nodes))
        self.assertEqual("[TextNode(This is text with a ,TextType.TEXT,None), TextNode(code block,TextType.CODE,None), TextNode( word,TextType.TEXT,None)]",str(new_nodes))
    def test_split_nodes_delimiter2(self):
        node = TextNode("**This text** starts with a **bold** word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual("[TextNode(This text,TextType.BOLD,None), TextNode( starts with a ,TextType.TEXT,None), TextNode(bold,TextType.BOLD,None), TextNode( word,TextType.TEXT,None)]",str(new_nodes))

if __name__ == "__main__":
    unittest.main()
