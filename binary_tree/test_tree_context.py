nodes = {
    "K": {"id": "K", "data": {"name": "Root"}, "children": ["C", "S"]},
    "C": {"id": "C", "data": {"name": "Child C"}, "children": ["N"]},
    "S": {"id": "S", "data": {"name": "Child S"}, "children": []},
    "N": {"id": "N", "data": {"name": "Node N"}, "children": []},
}


def find_root(node):
    if node is None:
        return None
    for child_id in node.get("children", []):
        child_node = nodes.get(child_id)
        if child_node:
            parent = find_root(child_node)
            if parent:
                return parent
    return node