class MyHashSet:

    def __init__(self):
        self._size = 1009
        self._boxes = [[] for _ in range(1009)]

    def add(self, key: int) -> None:
        idx = key % self._size
        if key not in self._boxes[idx]:
            self._boxes[idx].append(key)

    def remove(self, key: int) -> None:
        idx = key % self._size
        if key in self._boxes[idx]:
            self._boxes[idx].remove(key)
        

    def contains(self, key: int) -> bool:
        idx = key % self._size
        if key in self._boxes[idx]:
            return True
        else:
            return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)