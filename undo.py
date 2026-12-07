from riwayat import (angka_ke_teks, AKSI_TAMBAH, AKSI_UBAH_STOK, AKSI_UBAH_HARGA, AKSI_HAPUS)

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

def _rupiah(angka):
    from tampilan import format_rupiah
    return format_rupiah(angka)

def _deskripsi_entri(entri):
    aksi = entri["aksi"]
    kode = entri["kode_produk"]

    if aksi == AKSI_UBAH_STOK:
        return f"{aksi} produk {kode} (stok lama: {entri['data_pulih']})"
    if aksi == AKSI_UBAH_HARGA:
        return f"{aksi} produk {kode} (harga lama: {_rupiah(entri['data_pulih'])})"
    if aksi == AKSI_HAPUS:
        return f"{aksi} produk {kode} (akan kembali ke posisi ke-{entri['posisi'] + 1})"
    return f"{aksi} produk {kode}"

def lihat_aksi_terakhir():
    print("\n--- LIHAT AKSI TERAKHIR ---")

    # Wajib cek is_empty() dulu sebelum peek()
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return

    # Wajib memakai peek(), bukan pop() lalu push() ulang
    entri = stack_undo.peek()
    print(f"Aksi yang bisa dibatalkan: {stack_undo.size()}")
    print(f"Aksi terakhir: {_deskripsi_entri(entri)}")

def undo_terakhir():
    """KERANGKA: belum membatalkan apa pun. Diisi Angga (U3)."""
    print("\n--- UNDO AKSI TERAKHIR ---")
    print("Fitur Undo belum tersedia.")