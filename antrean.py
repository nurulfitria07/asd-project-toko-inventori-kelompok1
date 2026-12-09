from collections import deque   # wadah di dalam class Queue (sesuai LKPM Minggu 12)
from produk import daftar_produk, cari_index_by_kode
from validasi import input_jumlah_item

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

_nomor_terakhir = 0

def _sudah_di_keranjang(keranjang, kode):
    """True jika kode produk sudah ada di keranjang."""
    for item in keranjang:
        if item["kode_produk"] == kode:
            return True
    return False

def masuk_antrean():
    global _nomor_terakhir

    print("\n--- MASUK ANTREAN CHECKOUT ---")
    
    if len(daftar_produk) == 0:
        print("Belum ada produk yang tersimpan.")
        return
    
    nama = input("Nama pelanggan: ").strip()
    if nama == "":
        print("Nama pelanggan tidak boleh kosong.")
        return

    keranjang = []
    while True:
        kode = input("Kode produk (ketik 'selesai' untuk mengakhiri): ").strip()

        if kode.lower() == "selesai":
            if len(keranjang) == 0:
                print("Keranjang tidak boleh kosong. Tambahkan minimal 1 produk.")
                return   # pendaftaran gagal
            break

        if kode == "":
            print("Kode produk tidak boleh kosong.")
            continue

        index = cari_index_by_kode(kode)
        if index == -1:
            print(f"Produk dengan kode '{kode}' tidak ditemukan.")
            continue

        produk = daftar_produk[index]

        if _sudah_di_keranjang(keranjang, kode):
            print(f"Produk {produk['nama']} sudah ada di keranjang.")
            continue

        jumlah = input_jumlah_item(f"Jumlah {produk['nama']}: ")

        # Pengaman awal. Stok dicek lagi saat pelanggan dilayani (Q3).
        if jumlah > produk["stok"]:
            print(f"Stok produk {produk['nama']} tidak cukup "
                  f"(tersedia: {produk['stok']}).")
            continue

        keranjang.append({"kode_produk": kode, "jumlah": jumlah})
        print(f"  + {produk['nama']} x{jumlah} ditambahkan ke keranjang.")

    _nomor_terakhir += 1
    pelanggan = {
        "no_antrean": _nomor_terakhir,
        "nama_pelanggan": nama,
        "keranjang": keranjang,
    }
    antrean_checkout.enqueue(pelanggan)
    print(f"Pelanggan {nama} masuk antrean dengan nomor {_nomor_terakhir}. "
          f"Posisi antrean: {antrean_checkout.size()}.")
    
def lihat_antrean():
    print("Fitur Lihat antrean belum tersedia.")

def layani_terdepan():
    print("Fitur Layani pelanggan belum tersedia.")