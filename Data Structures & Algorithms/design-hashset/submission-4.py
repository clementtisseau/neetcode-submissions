class MyHashSet:

    def __init__(self):
        self._size = 1009
        self._boxes = [[] for _ in range(self._size)]

    def add(self, key: int) -> None:
        idx = key % 1009
        if key not in self._boxes[idx]:
            self._boxes[idx].append(key)


    def remove(self, key: int) -> None:
        idx = key % 1009
        if key in self._boxes[idx]:
            self._boxes[idx].remove(key)    # del is not possible, we need an index

    def contains(self, key: int) -> bool:
        idx = key % 1009
        if key in self._boxes[idx]:
            return True
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)