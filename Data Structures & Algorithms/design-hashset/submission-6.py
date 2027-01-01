class MyHashSet:

    def __init__(self):
        #[-1,-1, -1, -1, -1, -1]
        self.mySet = [-1 * 100] 

    def add(self, key: int) -> None:
        if key >= len(self.mySet):
            for _ in range(key):
                self.mySet.append(-1)

        self.mySet[key] = key

    def remove(self, key: int) -> None:
        if key < len(self.mySet):
            self.mySet[key] = -1
        
    def contains(self, key: int) -> bool:
        #-1,-1,3,-1.   
        if key < len(self.mySet) and self.mySet[key] == key:
            return True

        return False        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)