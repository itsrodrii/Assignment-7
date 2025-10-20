class Patient:
    def __init__(self, name, urgency):
        self.name = name
        self.urgency = int(urgency)

    def __repr__(self):
        return f"{self.name} ({self.urgency})"


class MinHeap:
    def __init__(self):
        self.data = []

    def _parent(self, index):
        return (index - 1) // 2 if index > 0 else None

    def _left(self, index):
        return 2 * index + 1

    def _right(self, index):
        return 2 * index + 2

    def heapify_up(self, index):
        while index > 0:
            parent = self._parent(index)
            if parent is not None and self.data[index].urgency < self.data[parent].urgency:
                self.data[index], self.data[parent] = self.data[parent], self.data[index]
                index = parent
            else:
                break

    def heapify_down(self, index):
        n = len(self.data)
        while True:
            left = self._left(index)
            right = self._right(index)
            smallest = index

            if left < n and self.data[left].urgency < self.data[smallest].urgency:
                smallest = left
            if right < n and self.data[right].urgency < self.data[smallest].urgency:
                smallest = right

            if smallest != index:
                self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
                index = smallest
            else:
                break

    def insert(self, patient):
        self.data.append(patient)
        self.heapify_up(len(self.data) - 1)

    def peek(self):
        return self.data[0] if self.data else None

    def remove_min(self):
        if not self.data:
            return None
        min_patient = self.data[0]
        last = self.data.pop()
        if self.data:
            self.data[0] = last
            self.heapify_down(0)
        return min_patient

    def print_heap(self):
        print("Current Queue:")
        for patient in self.data:
            print(f"- {patient.name} ({patient.urgency})")


if __name__ == "__main__":
    heap = MinHeap()
    heap.insert(Patient("Ella", 3))
    heap.insert(Patient("Kossi", 1))
    heap.insert(Patient("Rema", 5))
    heap.insert(Patient("John", 2))

    heap.print_heap()

    print("\nMost urgent (peek):", heap.peek())
    served = heap.remove_min()
    print("Served:", served)
    heap.print_heap()

    empty_heap = MinHeap()
    print("\nRemoving from empty heap returns:", empty_heap.remove_min())

    heap.insert(Patient("Nai", 2))
    heap.insert(Patient("Gautier", 2))
    heap.print_heap()


"""
Design Memo:

In this project, I created two systems that show how data structures can be used in real hospital situations. 
The first one was a doctor reporting tree, and the second was an emergency queue for patients. 
Both use different structures to solve different problems.
A tree works well for the doctor structure because it shows hierarchy clearly. 
Each doctor can have people reporting to them just like parent and child nodes in a tree. 
It helps represent how supervision flows in a hospital, starting from the head doctor down to the others. 
Using a binary tree also makes it easy to go through the structure in different ways using traversals.
Preorder, inorder, and postorder traversals are each useful for different things. 
Preorder can show the chain of command from top to bottom, inorder can help when we want an ordered or alphabetical list of doctors, and postorder is good for when tasks need to be completed from the bottom level up. 
These methods make it easy to view or process data in different ways depending on the situation.
The emergency queue uses a min-heap, which is great for organizing patients by urgency. 
The most urgent patient is always at the top, and when new ones come in, the heap reorders itself automatically. 
This helps simulate real-life emergency systems where patients must be treated based on need, not arrival time. Together, both systems show how trees and heaps can be used to manage complex situations efficiently.

"""