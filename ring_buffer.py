#!/usr/bin/env python3
"""Ring buffer (circular buffer) implementation."""
import sys

class RingBuffer:
    def __init__(self, capacity):
        self.buf = [None]*capacity; self.cap = capacity
        self.head = 0; self.tail = 0; self.size = 0
    def push(self, item):
        self.buf[self.tail] = item
        if self.size == self.cap: self.head = (self.head+1) % self.cap
        else: self.size += 1
        self.tail = (self.tail+1) % self.cap
    def pop(self):
        if self.size == 0: return None
        item = self.buf[self.head]
        self.head = (self.head+1) % self.cap; self.size -= 1
        return item
    def peek(self): return self.buf[self.head] if self.size else None
    def __len__(self): return self.size
    def __iter__(self):
        idx = self.head
        for _ in range(self.size):
            yield self.buf[idx]; idx = (idx+1) % self.cap
    def __repr__(self): return f"RingBuffer({list(self)})"

if __name__ == '__main__':
    rb = RingBuffer(5)
    print("Ring Buffer (capacity=5):\n")
    for i in range(8):
        rb.push(i)
        print(f"  push({i}) → {rb} (size={len(rb)})")
    print()
    while len(rb):
        v = rb.pop()
        print(f"  pop() → {v}, remaining: {rb}")
