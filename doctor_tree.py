class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    def __init__(self):
        self.root = None

    def insert(self, parent_name, employee_name, side):
        if side is None:
            return False
        side = side.lower()
        if side not in ("left", "right"):
            return False

        new_node = DoctorNode(employee_name)
        if self.root is None:
            return False

        queue = [self.root]
        while queue:
            node = queue.pop(0)
            if node.name == parent_name:
                if side == "left":
                    if node.left is None:
                        node.left = new_node
                        return True
                    else:
                        return False
                else:
                    if node.right is None:
                        node.right = new_node
                        return True
                    else:
                        return False
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return False

    def preorder(self, node):
        result = []
        if node:
            result.append(node.name)
            result.extend(self.preorder(node.left))
            result.extend(self.preorder(node.right))
        return result

    def inorder(self, node):
        result = []
        if node:
            result.extend(self.inorder(node.left))
            result.append(node.name)
            result.extend(self.inorder(node.right))
        return result

    def postorder(self, node):
        result = []
        if node:
            result.extend(self.postorder(node.left))
            result.extend(self.postorder(node.right))
            result.append(node.name)
        return result


if __name__ == "__main__":
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Ahmad")
    tree.insert("Dr. Ahmad", "Dr. Koutoglo", "left")
    tree.insert("Dr. Ahmad", "Dr. Ashley", "right")
    tree.insert("Dr. Koutoglo", "Dr. Jerome", "left")
    tree.insert("Dr. Ashley", "Dr. Michael", "right")

    print("Preorder:", tree.preorder(tree.root))
    print("Inorder:", tree.inorder(tree.root))
    print("Postorder:", tree.postorder(tree.root))
