import unittest

from htmlnode import HTMLNode,LeafNode

class TestHTMLNode(unittest.TestCase):
    def test_01_basic_html_node(self):
        html_node = HTMLNode("p","Test HTML Node")
        self.assertEqual(html_node.tag,"p")
        self.assertEqual(html_node.value,"Test HTML Node")
        self.assertEqual(html_node.children,None)
        self.assertEqual(html_node.props,None)

    def test_02_props_to_html(self):
        html_node = HTMLNode("p","Test HTML Node", [], {"href":"https://www.google.com","target":"_blank"})
        self.assertEqual(html_node.props_to_html(), ' href="https://www.google.com" target="_blank"')

    def test_03_node_to_string(self):
        html_node = HTMLNode("p","Test HTML Node", [], {"href":"https://www.google.com","target":"_blank"})
        self.assertEqual(f"{html_node}", "HTMLNode(p,Test HTML Node,[],{'href': 'https://www.google.com', 'target': '_blank'})")

    def test_04_leaf_to_html(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_05_leaf_to_html_with_props(self):
        node = LeafNode("a", "Go to link",{"href":"https://www.somewebsite.com"})
        self.assertEqual(node.to_html(),'<a href="https://www.somewebsite.com">Go to link</a>')

    

if __name__ == "__main__":
    unittest.main()

