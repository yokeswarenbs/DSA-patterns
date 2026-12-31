
# Day 30 - Queue and Deque

from collections import deque

# 1. Basic Queue
queue = []
queue.append(10)
queue.append(20)
queue.append(30)

queue.pop(0)

print(queue)
print(queue[0])


# 2. Queue Operations
queue = [5, 10, 15, 20, 25]

queue.pop(0)
queue.pop(0)

queue.append(30)
queue.append(35)

print(queue)
print(queue[0])


# 3. Deque
queue = deque([5, 10, 15])

queue.append(20)
queue.popleft()

print(queue)
print(queue[0])


# 4. Moving Average - O(n)
class MovingAverage:
    def __init__(self, size):
        self.size = size
        self.queue = deque()

    def next(self, val):
        self.queue.append(val)

        if len(self.queue) > self.size:
            self.queue.popleft()

        return sum(self.queue) / len(self.queue)


m = MovingAverage(3)

print(m.next(10))
print(m.next(20))
print(m.next(30))
print(m.next(40))


# 5. Moving Average - O(1)
class MovingAverageOptimized:
    def __init__(self, size):
        self.total = 0
        self.size = size
        self.queue = deque()

    def next(self, val):
        self.queue.append(val)
        self.total += val

        if len(self.queue) > self.size:
            self.total -= self.queue.popleft()

        return self.total / len(self.queue)


m = MovingAverageOptimized(3)

print(m.next(10))
print(m.next(20))
print(m.next(30))
print(m.next(40))
