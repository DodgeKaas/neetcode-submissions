class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity: int = capacity
        self.length: int = 0
        self.array: list = [0] * capacity


    def get(self, i: int) -> int:
        return self.array[i]


    def set(self, i: int, n: int) -> None:
        self.array[i] = n
        return None


    def pushback(self, n: int) -> None:
        if self.length >= self.capacity:
            self.resize()
        self.array[self.length] = n
        self.length += 1        
        return None


    def popback(self) -> int:
        self.length -= 1
        element: int = self.array[self.length]
        self.array[self.length] = 0
        return element
 

    def resize(self) -> None:
        capList = [0] * self.capacity
        self.capacity *= 2
        self.array = self.array + capList


    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity

