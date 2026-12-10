from riwayat import (angka_ke_teks, AKSI_TAMBAH, AKSI_UBAH_STOK, AKSI_UBAH_HARGA, AKSI_HAPUS)
from riwayat import catat_riwayat, ringkasan_produk, AKSI_UNDO

class Stack:
    def __init__(self):
        self._isi = []   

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

def kosongkan_undo():
    while not stack_undo.is_empty():
        stack_undo.pop()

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

    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return

    entri = stack_undo.peek()
    print(f"Aksi yang bisa dibatalkan: {stack_undo.size()}")
    print(f"Aksi terakhir: {_deskripsi_entri(entri)}")

def undo_terakhir():
    print("\n--- UNDO AKSI TERAKHIR ---")
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return

    from produk import daftar_produk, cari_index_by_kode, hapus_inti, sisip_inti
    from update import ubah_stok_inti, ubah_harga_inti

    entri = stack_undo.pop()
    aksi = entri["aksi"]
    kode = entri["kode_produk"]

    if aksi == AKSI_TAMBAH:
        hasil = hapus_inti(kode)
        if hasil is None:
            print(f"Undo gagal: produk dengan kode '{kode}' tidak ditemukan.")
            return
        produk, _posisi = hasil
        catat_riwayat(AKSI_UNDO, produk, ringkasan_produk(produk), "-",
                      aksi_dibatalkan=aksi)
        print(f"Undo berhasil: penambahan produk {produk['nama']} dibatalkan.")

    elif aksi == AKSI_UBAH_STOK:
        stok_lama = entri["data_pulih"]
        stok_sekarang = ubah_stok_inti(kode, stok_lama)
        if stok_sekarang is None:
            print(f"Undo gagal: produk dengan kode '{kode}' tidak ditemukan.")
            return
        produk = daftar_produk[cari_index_by_kode(kode)]
        catat_riwayat(AKSI_UNDO, produk, str(stok_sekarang), str(stok_lama),
                      aksi_dibatalkan=aksi)
        print(f"Undo berhasil: stok produk {produk['nama']} dikembalikan dari "
              f"{stok_sekarang} menjadi {stok_lama}.")

    elif aksi == AKSI_UBAH_HARGA:
        harga_lama = entri["data_pulih"]
        harga_sekarang = ubah_harga_inti(kode, harga_lama)
        if harga_sekarang is None:
            print(f"Undo gagal: produk dengan kode '{kode}' tidak ditemukan.")
            return
        produk = daftar_produk[cari_index_by_kode(kode)]
        catat_riwayat(AKSI_UNDO, produk, angka_ke_teks(harga_sekarang),
                      angka_ke_teks(harga_lama), aksi_dibatalkan=aksi)
        print(f"Undo berhasil: harga produk {produk['nama']} dikembalikan dari "
              f"{_rupiah(harga_sekarang)} menjadi {_rupiah(harga_lama)}.")

    elif aksi == AKSI_HAPUS:
        produk = entri["data_pulih"]
        sisip_inti(entri["posisi"], produk)
        catat_riwayat(AKSI_UNDO, produk, "-", ringkasan_produk(produk),
                      aksi_dibatalkan=aksi)
        print(f"Undo berhasil: produk {produk['nama']} dikembalikan ke daftar.")
