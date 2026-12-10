from collections import deque   # wadah di dalam class Queue (sesuai LKPM Minggu 12)
from produk import daftar_produk, cari_index_by_kode
from validasi import input_jumlah_item
from produk import daftar_produk, cari_index_by_kode
from tampilan import format_rupiah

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
    print("\n--- LIHAT ANTREAN ---")

    if antrean_checkout.is_empty():
        print("Antrean kosong.")
        return

    print(f"Jumlah pelanggan menunggu: {antrean_checkout.size()}\n")

    # Isi tabel dari to_list()
    semua_baris = []
    for posisi, pelanggan in enumerate(antrean_checkout.to_list(), start=1):
        jumlah_jenis = len(pelanggan["keranjang"])
        total_unit = sum(item["jumlah"] for item in pelanggan["keranjang"])
        semua_baris.append([
            str(posisi),
            str(pelanggan["no_antrean"]),
            pelanggan["nama_pelanggan"],
            str(jumlah_jenis),
            str(total_unit),
        ])

    _cetak_tabel_teks(
        ["Posisi", "No. Antrean", "Nama Pelanggan", "Jumlah Jenis Produk", "Total Unit"],
        ["kanan", "kanan", "kiri", "kanan", "kanan"], semua_baris)

    depan = antrean_checkout.front()
    print(f"\nTerdepan: no. {depan['no_antrean']} {depan['nama_pelanggan']}.")

def _cetak_tabel_teks(nama_kolom, rata_kolom, semua_baris):
    lebar = []
    for i, nama in enumerate(nama_kolom):
        panjang_isi = [len(baris[i]) for baris in semua_baris]
        lebar.append(max([len(nama)] + panjang_isi))

    def rata(teks, i):
        if rata_kolom[i] == "kanan":
            return teks.rjust(lebar[i])
        return teks.ljust(lebar[i])

    print(" │ ".join(rata(nama, i) for i, nama in enumerate(nama_kolom)))
    print("─┼─".join("─" * w for w in lebar))
    for baris in semua_baris:
        print(" │ ".join(rata(sel, i) for i, sel in enumerate(baris)))

def tampilkan_keranjang(pelanggan):
    print(f"\nPelanggan terdepan: no. {pelanggan['no_antrean']} "
          f"{pelanggan['nama_pelanggan']}\n")

    total = 0
    semua_baris = []
    for item in pelanggan["keranjang"]:
        produk = daftar_produk[cari_index_by_kode(item["kode_produk"])]
        subtotal = produk["harga"] * item["jumlah"]
        total += subtotal
        semua_baris.append([
            produk["nama"],
            str(item["jumlah"]),
            format_rupiah(produk["harga"]),
            format_rupiah(subtotal),
        ])

    _cetak_tabel_teks(["Produk", "Jumlah", "Harga Satuan", "Subtotal"],
                      ["kiri", "kanan", "kanan", "kanan"], semua_baris)
    print(f"\nTotal belanja: {format_rupiah(total)}")
    return total

from validasi import input_konfirmasi
from update import ubah_stok_inti
from riwayat import catat_riwayat, AKSI_CHECKOUT
from undo import kosongkan_undo

def _periksa_keranjang(pelanggan):
    for item in pelanggan["keranjang"]:
        kode = item["kode_produk"]
        index = cari_index_by_kode(kode)
        if index == -1:
            return f"produk {kode} sudah tidak ada"

        produk = daftar_produk[index]
        if item["jumlah"] > produk["stok"]:
            return (f"stok {produk['nama']} tidak cukup "
                    f"(diminta {item['jumlah']}, tersedia {produk['stok']})")
    return None


def layani_terdepan():
    print("\n--- LAYANI PELANGGAN TERDEPAN ---")

    # Wajib cek is_empty() dulu sebelum front()
    if antrean_checkout.is_empty():
        print("Tidak ada pelanggan dalam antrean.")
        return

    pelanggan = antrean_checkout.front()   # mengintip, urutan tidak berubah
    nama = pelanggan["nama_pelanggan"]
    nomor = pelanggan["no_antrean"]

    # Putaran 1: periksa semua item terhadap data produk SAAT INI
    alasan = _periksa_keranjang(pelanggan)
    if alasan is not None:
        antrean_checkout.dequeue()   # gagal divalidasi: pelanggan dikeluarkan
        print(f"Pelanggan {nama} (no. {nomor}) tidak dapat dilayani: "
              f"{alasan}. Pelanggan dikeluarkan dari antrean.")
        return

    total = tampilkan_keranjang(pelanggan)
    print()

    if not input_konfirmasi("Layani pelanggan ini? (y/n): "):
        print(f"Pelayanan dibatalkan. Pelanggan {nama} tetap berada "
              f"di urutan terdepan.")
        return

    # Putaran 2: semua item sudah lolos, sekarang stok boleh dikurangi
    for item in pelanggan["keranjang"]:
        kode = item["kode_produk"]
        produk = daftar_produk[cari_index_by_kode(kode)]
        stok_baru = produk["stok"] - item["jumlah"]
        stok_lama = ubah_stok_inti(kode, stok_baru)

        catat_riwayat(AKSI_CHECKOUT, produk, str(stok_lama), str(stok_baru))

    # [Q5] Checkout adalah titik final: aksi sebelumnya tidak boleh di-undo lagi
    kosongkan_undo()
    antrean_checkout.dequeue()  
    print(f"Checkout berhasil: pelanggan {nama} (no. {nomor}) dilayani. "
          f"Total {format_rupiah(total)}.")