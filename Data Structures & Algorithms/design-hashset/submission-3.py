class MyHashSet:

    def __init__(self):
        self._size = 1009
        self._boxes = [[] for _ in range(self._size)]
    
    def _box(self, key: int) -> List[int]:
        return self._boxes[key % self._size]


    def add(self, key: int) -> None:
        box = self._box(key)
        if key not in box:
            box.append(key)
        
    def remove(self, key: int) -> None:
        box = self._box(key)
        if key in box:
            box.remove(key)

    def contains(self, key: int) -> bool:
        return key in self._box(key)

# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)