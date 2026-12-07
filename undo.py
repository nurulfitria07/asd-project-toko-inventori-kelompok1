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
    
stack_undo = Stack()

def rekam_undo(aksi, kode_produk, data_pulih, posisi=None):
    entri = {
        "aksi": aksi,
        "kode_produk": kode_produk,
        "data_pulih": data_pulih,
    }
    if posisi is not None:
        entri["posisi"] = posisi
    stack_undo.push(entri)