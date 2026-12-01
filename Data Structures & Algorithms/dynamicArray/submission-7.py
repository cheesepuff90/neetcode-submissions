class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.arr = [0] * self.capacity
        self.curLen = 0

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if self.curLen == self.capacity:
            self.resize()
        self.arr[self.curLen] = n
        self.curLen += 1

    def popback(self) -> int:
        if self.curLen > 0:
            self.curLen -= 1
        return self.arr[self.curLen]

    def resize(self) -> None:
        self.capacity *= 2
        newArr = [0] * self.capacity

        for i, item in enumerate(self.arr):
            newArr[i] = item
        
        self.arr = newArr

    def getSize(self) -> int:
        return self.curLen
    
    def getCapacity(self) -> int:
        return self.capacity
