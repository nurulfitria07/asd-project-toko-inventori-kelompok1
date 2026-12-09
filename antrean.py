from collections import deque   # wadah di dalam class Queue (sesuai LKPM Minggu 12)

class Queue:

    def __init__(self):
        self._data = deque()   # awalan _ berarti "jangan diakses dari luar"

    def enqueue(self, item):
        self._data.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self._data.popleft()

    def front(self):
        if self.is_empty():
            return None
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def to_list(self):
        return list(self._data)
    
antrean_checkout = Queue()

def masuk_antrean():
    print("Fitur Masuk antrean belum tersedia.")

def lihat_antrean():
    print("Fitur Lihat antrean belum tersedia.")

def layani_terdepan():
    print("Fitur Layani pelanggan belum tersedia.")