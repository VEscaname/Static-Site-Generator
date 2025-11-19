from textnode import TextNode, TextType 
from htmlnode import LeafNode

def text_node_to_html_node(text_node):
    match text_node.text_type:
        case TextType.TEXT:
            return LeafNode(tag=None,value=text_node.text)

        case TextType.BOLD:
            return LeafNode(tag="b",value=text_node.text)

        case TextType.ITALIC:
            return LeafNode(tag="i",value=text_node.text)

        case TextType.CODE:
            return LeafNode(tag="code",value=text_node.text)

        case TextType.LINKS:
            return LeafNode(tag="a",value=text_node.text,props={"href":text_node.url})

        case TextType.IMAGES:
            return LeafNode(tag="img",value="",props={"src":text_node.url,"alt":text_node.text})

        case _:
            raise Exception("Invalid Text Type")

def split_nodes_delimiter(old_nodes,delimiter, text_type):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
        if old_node.text.count(delimiter) % 2 != 0:
            raise Exception(f"Invalid node: The node {old_node.text} doesn't contain matching {delimiter} delimiters")

        start_with_delimiter = int(old_node.text.startswith(delimiter))
        substrings = old_node.text.split(delimiter)
        txt_nodes = []

        for i in range(start_with_delimiter,len(substrings)):
            txt_type = TextType.TEXT if i % 2 == 0 else text_type
            txt_nodes.append(TextNode(substrings[i],txt_type))
        new_nodes.extend(txt_nodes)

    return new_nodes

