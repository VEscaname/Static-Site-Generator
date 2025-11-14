import unittest

from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_01(self):
        html_node = HTMLNode("p","Test HTML Node")
        self.assertEqual(html_node.tag,"p")
        self.assertEqual(html_node.value,"Test HTML Node")
        self.assertEqual(html_node.children,None)
        self.assertEqual(html_node.props,None)

    def test_02(self):
        html_node = HTMLNode("p","Test HTML Node", [], {"href":"https://www.google.com","target":"_blank"})
        self.assertEqual(html_node.props_to_html(), ' href="https://www.google.com" target="_blank"')

    def test_03(self):
        html_node = HTMLNode("p","Test HTML Node", [], {"href":"https://www.google.com","target":"_blank"})
        self.assertEqual(f"{html_node}", "HTMLNode(p,Test HTML Node,[],{'href': 'https://www.google.com', 'target': '_blank'})")

if __name__ == "__main__":
    unittest.main()

