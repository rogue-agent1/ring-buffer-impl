#!/usr/bin/env python3
"""ring_buffer — Fixed-size circular buffer with O(1) operations. Zero deps."""
import sys

class RingBuffer:
    def __init__(self, capacity):
        self.capacity = capacity
        self.buffer = [None] * capacity
        self.head = 0
        self.tail = 0
        self.size = 0

    def push(self, item):
        self.buffer[self.tail] = item
        self.tail = (self.tail + 1) % self.capacity
        if self.size == self.capacity:
            self.head = (self.head + 1) % self.capacity
        else:
            self.size += 1

    def pop(self):
        if self.size == 0:
            raise IndexError("empty buffer")
        item = self.buffer[self.head]
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return item

    def peek(self):
        if self.size == 0:
            raise IndexError("empty buffer")
        return self.buffer[self.head]

    def __len__(self):
        return self.size

    def __iter__(self):
        idx = self.head
        for _ in range(self.size):
            yield self.buffer[idx]
            idx = (idx + 1) % self.capacity

    def __repr__(self):
        return f"RingBuffer({list(self)})"

def main():
    rb = RingBuffer(5)
    for i in range(8):
        rb.push(i)
        print(f"push({i}) -> {rb} (size={len(rb)})")
    print(f"\npop: {rb.pop()}")
    print(f"pop: {rb.pop()}")
    print(f"peek: {rb.peek()}")
    print(f"remaining: {rb}")

if __name__ == "__main__":
    main()
