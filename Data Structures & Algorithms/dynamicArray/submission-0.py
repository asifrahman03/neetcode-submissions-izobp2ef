class DynamicArray:
    
    def __init__(self, capacity: int):
        self.arr = [-1] * capacity
        self.size = 0 

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if self.size == len(self.arr):
            self.resize()
        self.arr[self.size] = n
        self.size += 1

    def popback(self) -> int:
        val = self.arr[self.size-1]
        self.arr[self.size-1] = -1
        self.size -= 1
        return val

    def resize(self) -> None:
        newCap = len(self.arr) * 2
        new_arr = [-1] * newCap
        for i in range(len(self.arr)):
            new_arr[i] = self.arr[i]
        self.arr = new_arr

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return len(self.arr)