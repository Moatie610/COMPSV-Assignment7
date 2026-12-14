"""Emergency Room Priority Queue (`emergency_queue.py`).

Implements a `Patient` class (urgency 1 = highest priority, 10 = lowest) and
an array-backed `MinHeap` priority queue to serve the most urgent patient first.
"""


class Patient:
    """Represents an emergency room patient and urgency score (1 is most urgent)."""

    def __init__(self, name, urgency):
        if not isinstance(urgency, int) or not (1 <= urgency <= 10):
            raise ValueError("Urgency must be an integer between 1 (most urgent) and 10.")
        self.name = name
        self.urgency = urgency


class MinHeap:
    """Min-heap priority queue of `Patient` objects ordered by lowest urgency score."""

    def __init__(self):
        self.data = []

    def _parent_index(self, index):
        return (index - 1) // 2

    def _left_child_index(self, index):
        return 2 * index + 1

    def _right_child_index(self, index):
        return 2 * index + 2

    def heapify_up(self, index):
        """Restore min-heap property upward from `index`."""
        while index > 0:
            parent_idx = self._parent_index(index)
            if self.data[index].urgency < self.data[parent_idx].urgency:
                self.data[index], self.data[parent_idx] = self.data[parent_idx], self.data[index]
                index = parent_idx
            else:
                break

    def heapify_down(self, index):
        """Restore min-heap property downward from `index`."""
        size = len(self.data)
        while True:
            smallest = index
            left = self._left_child_index(index)
            right = self._right_child_index(index)

            if left < size and self.data[left].urgency < self.data[smallest].urgency:
                smallest = left

            if right < size and self.data[right].urgency < self.data[smallest].urgency:
                smallest = right

            if smallest != index:
                self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
                index = smallest
            else:
                break

    def insert(self, patient):
        """Add a `Patient` to the heap and bubble up to preserve heap order."""
        self.data.append(patient)
        self.heapify_up(len(self.data) - 1)

    def peek(self):
        """Return the highest-priority (lowest urgency score) `Patient` without removing."""
        if not self.data:
            return None
        return self.data[0]

    def remove_min(self):
        """Remove and return the `Patient` with the lowest urgency score."""
        if not self.data:
            return None
        if len(self.data) == 1:
            return self.data.pop()

        most_urgent = self.data[0]
        self.data[0] = self.data.pop()
        self.heapify_down(0)
        return most_urgent

    def print_heap(self):
        """Print each patient's name and urgency score in the current heap array."""
        print("Current Queue:")
        for patient in self.data:
            print(f"- {patient.name} ({patient.urgency})")


if __name__ == "__main__":
    p1 = Patient("Riley", 2)
    print(p1.name)
    print(p1.urgency)

    print("\n--- Emergency Intake Heap Demo ---")
    heap = MinHeap()
    heap.insert(Patient("Jordan", 3))
    heap.insert(Patient("Taylor", 1))
    heap.insert(Patient("Avery", 5))
    heap.print_heap()

    next_up = heap.peek()
    print("\nNext up:", next_up.name, next_up.urgency)

    served = heap.remove_min()
    print("Served:", served.name)
    heap.print_heap()

    # Additional patients & edge-case checks
    heap.insert(Patient("Morgan", 2))
    heap.insert(Patient("Casey", 4))
    heap.insert(Patient("Sam", 1))
    print("\nAfter additional arrivals:")
    heap.print_heap()

    empty_heap = MinHeap()
    print("\nEmpty peek:", empty_heap.peek())
    print("Empty remove_min:", empty_heap.remove_min())


"""
Design Memo (227 words):
A binary tree is well suited for modeling a hospital doctor reporting structure
because clinical leadership naturally forms a parent-child hierarchy where
attending physicians or department leads oversee direct reports across branches.
Each DoctorNode captures a doctor's reporting links while preserving clear
lines of supervision and accountability.

Software engineers use different tree traversals depending on the operational
workflow needed. Preorder traversal visits the manager before subordinates,
making it useful for top-down reporting rosters, leadership directories, or
cascading notification trees. Inorder traversal visits the left subtree, current
node, and right subtree in sequence, which is helpful for structured or sorted
views when a tree is ordered. Postorder traversal processes children before their
parent, making it ideal for bottom-up rollups, resource sign-offs, or safely
tearing down or auditing dependent branches before finalizing the lead.

For emergency room intake, a min-heap priority queue models real-time urgency
far better than a standard FIFO queue because critical cases ranked at severity
level 1 must be seen ahead of lower-urgency arrivals regardless of arrival
order. By storing patients in an array-backed min-heap with `heapify_up` on
insertion and `heapify_down` on removal, the system retrieves the
highest-priority patient in O(1) time via `peek()` and updates priorities in
O(log n) time as new emergencies arrive and patients are treated. Together,
trees and heaps give hospital systems clean structural representation for
hierarchies alongside fast, real-time triage scheduling.
"""
