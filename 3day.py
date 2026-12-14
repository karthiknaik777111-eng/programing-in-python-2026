from collections import deque

q = deque([10, 20, 30, 40, 50])

n = int(input("Enter N: "))

stack = []

for i in range(n):
    stack.append(q.popleft())

while stack:
    q.appendleft(stack.pop())

print("Queue:", list(q))