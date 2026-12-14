"""Hospital Doctor Reporting Hierarchy (`doctor_tree.py`).

Models a doctor reporting structure using a binary tree (`DoctorNode` and
`DoctorTree`) with recursive insertion and preorder, inorder, and postorder
traversals.
"""


class DoctorNode:
    """Stores a doctor's name and references to left and right direct reports."""

    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    """Manages the doctor reporting tree starting from `root`."""

    def __init__(self):
        self.root = None

    def insert(self, parent_name, doctor_name, side, current_node=None, _is_root_call=True):
        """Recursively insert `doctor_name` on `left` or `right` of `parent_name`."""
        if not isinstance(side, str) or side.strip().lower() not in ("left", "right"):
            print(f"Invalid side '{side}'. Choose 'left' or 'right'.")
            return False

        clean_side = side.strip().lower()

        if self.root is None:
            print("Cannot insert report: tree root is not set.")
            return False

        if current_node is None:
            current_node = self.root

        if current_node.name == parent_name:
            if clean_side == "left":
                if current_node.left is None:
                    current_node.left = DoctorNode(doctor_name)
                    return True
                print(f"Left slot under {parent_name} is already occupied by {current_node.left.name}.")
                return False

            if current_node.right is None:
                current_node.right = DoctorNode(doctor_name)
                return True
            print(f"Right slot under {parent_name} is already occupied by {current_node.right.name}.")
            return False

        found_left = False
        found_right = False

        if current_node.left is not None:
            found_left = self.insert(
                parent_name,
                doctor_name,
                clean_side,
                current_node.left,
                _is_root_call=False,
            )

        if not found_left and current_node.right is not None:
            found_right = self.insert(
                parent_name,
                doctor_name,
                clean_side,
                current_node.right,
                _is_root_call=False,
            )

        if not found_left and not found_right:
            if _is_root_call:
                print(f"Parent '{parent_name}' does not exist in the tree.")
            return False

        return True

    def preorder(self, node):
        """Visit root, then left subtree, then right subtree."""
        if node is None:
            return []
        return [node.name] + self.preorder(node.left) + self.preorder(node.right)

    def inorder(self, node):
        """Visit left subtree, then root, then right subtree."""
        if node is None:
            return []
        return self.inorder(node.left) + [node.name] + self.inorder(node.right)

    def postorder(self, node):
        """Visit left subtree, then right subtree, then root."""
        if node is None:
            return []
        return self.postorder(node.left) + self.postorder(node.right) + [node.name]


if __name__ == "__main__":
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Croft")

    tree.insert("Dr. Croft", "Dr. Goldsmith", "right")
    tree.insert("Dr. Croft", "Dr. Phan", "left")
    tree.insert("Dr. Phan", "Dr. Carson", "right")
    tree.insert("Dr. Phan", "Dr. Morgan", "left")

    print("Preorder:", tree.preorder(tree.root))
    print("Inorder:", tree.inorder(tree.root))
    print("Postorder:", tree.postorder(tree.root))

    # Edge-case checks
    print("\n--- Edge Case Checks ---")
    tree.insert("Dr. Unknown", "Dr. Adams", "left")       # Non-existent parent
    tree.insert("Dr. Croft", "Dr. Adams", "top")          # Invalid side
    tree.insert("Dr. Croft", "Dr. Adams", "left")         # Occupied left slot
