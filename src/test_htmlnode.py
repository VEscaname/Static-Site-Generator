import unittest

from htmlnode import HTMLNode,LeafNode,ParentNode
from textnode import TextNode, TextType
from text_to_html import text_node_to_html_node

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

    def test_06_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_07_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
        
    def test_08_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.to_html(), "This is a text node")

    def test_09_bold(self):
        node = TextNode("This is a bold text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.to_html(), "<b>This is a bold text node</b>")


    def test_10_img(self):
        node = TextNode("This is an image", TextType.IMAGES,"img_url.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.to_html(), '<img src="img_url.com" alt="This is an image"></img>')


    def test_11_link(self):
        node = TextNode("This is a link", TextType.LINKS,"linktoadifferentsite.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.to_html(), '<a href="linktoadifferentsite.com">This is a link</a>')


if __name__ == "__main__":
    unittest.main()

