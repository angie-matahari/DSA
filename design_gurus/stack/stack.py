from typing import Any


class Stack:
    def __init__(self, size=0) -> None:
        self.stack = []
        self.top = -1
        self.size = size

    def is_empty(self) -> bool:
        return self.stack == []
        return self.top == -1

    def is_full(self) -> bool:
        if not self.size:
            return False
        return len(self.stack) == self.size

    def push(self, data: Any) -> None:
        if self.is_full():
            raise Exception("Stock is full.")
        self.stack.append(data)

    def pop(self) -> Any:
        if self.is_empty():
            raise Exception("Stack is empty.")
        return self.stack.pop()

    def peek(self) -> Any:
        if self.is_empty():
            raise Exception("Stack is empty.")
        return self.stack[-1]
