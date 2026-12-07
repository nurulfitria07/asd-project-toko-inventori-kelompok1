class Stack:
    def __init__(self):
        self._isi = []   # wadah; awalan _ berarti "jangan diakses dari luar"

    def push(self, item):
        self._isi.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self._isi.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self._isi[-1]

    def is_empty(self):
        return len(self._isi) == 0

    def size(self):
        return len(self._isi)