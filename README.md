# Sistem Manajemen Toko / Inventori

## 1. Nama dan Anggota

**Kelompok:1** 

| No|            Nama            |      NIM      |
|---|----------------------------|---------------|
| 1 | Ikhwan Nurhakim Pratidina  | [25083000003] |
| 2 | Nurul Fitria               | [25083000005] |
| 3 | Angga Faisal Abi           | [25083000054] |
| 4 | Raysah Naysila Ulima Bahri | [25083000056] |
| 5 | Nala Adyuta Insani         | [25083000057] |

## 2. Deskripsi

Sistem Manajemen Toko / Inventori adalah program berbasis terminal yang ditulis dengan Python untuk membantu operator mengelola data produk toko. Data produk disimpan dalam list berisi dictionary (array of struct) dengan atribut kode, nama, kategori, harga, dan stok. Program dilengkapi validasi input agar data yang masuk selalu benar dan konfirmasi sebelum penghapusan agar tidak terjadi salah hapus.

Pada Tahap 2, sistem mencatat **riwayat transaksi** setiap kali produk ditambah,
stok diubah, harga diubah, atau produk dihapus. Riwayat disimpan dalam
**Doubly Linked List** buatan sendiri (`riwayat.py`), bukan list atau deque bawaan
Python. Seluruh data hanya berada di memori, sehingga hilang saat program ditutup.

## 3. Cara Menjalankan

```bash
git clone https://github.com/nurulfitria07/asd-project-toko-kelompok1.git
cd asd-project-toko-kelompok1
python main.py
```

Pastikan Python 3.8 atau lebih sudah terpasang. Program tidak membutuhkan library tambahan.

Struktur folder:

```
asd-project-toko-kelompok1/
├── main.py         # menu utama & routing
├── produk.py       # data store + struct + tambah produk baru
├── validasi.py     # semua validasi input
├── update.py       # update stok & update harga
├── tampilan.py     # format tabel & rupiah + tampilkan semua produk
├── pencarian.py    # cari produk
├── hapus.py        # hapus produk
├── riwayat.py      # Node, Doubly Linked List, catat_riwayat() (R1)
├── riwayat_terbaru.py # R4
├── catatan-tahap2.md  # catatan teknis Tahap 2
└── README.md
```

## 4. Fitur yang Sudah Ada

| Menu |                                               Fitur                                                        |      File      |
|------|------------------------------------------------------------------------------------------------------------|----------------|
|   1  | Tambah produk baru (kode tidak boleh kosong dan tidak boleh duplikat)                                      | `produk.py`    |
|   2  | Tampilkan semua produk dalam bentuk tabel rapi                                                             | `tampilan.py`  |
|   3  | Cari produk berdasarkan kode (persis sama) atau nama (mengandung kata kunci, tidak peka huruf besar/kecil) | `pencarian.py` |
|   4  | Update stok produk (mengganti dengan nilai baru)                                                           | `update.py`    |
|   5  | Update harga produk (harus lebih dari 0)                                                                   | `update.py`    |
|   6  | Hapus produk setelah operator konfirmasi y/n                                                               | `hapus.py`     |
|   0  | Keluar dari program                                                                                        | `main.py`      |

Fitur pendukung: validasi input teks, harga, stok, dan konfirmasi (`validasi.py`), serta format harga rupiah (contoh: `Rp 15.000`).

### Fitur Tahap 2: Riwayat Transaksi (Linked List)

|Kode|          Fitur          |Menu|                        Keterangan                           |
|----|-------------------------|----|-------------------------------------------------------------|
| R1 | Pencatatan otomatis     | -  | Dicatat setelah F1, F4, F5, dan F6 berhasil                 |
|    |                         |    | Aksi gagal atau dibatalkan tidakdicatat.                    |
| R2 | Tampilkan semua riwayat | 7  | Dari terlama ke terbaru, dengan ringkasan jumlah per aksi   |
| R3 | Riwayat per produk      | 8  | Berdasarkan kode produk. Produk yang sudah dihapus tetap    |
|    |                         |    | bisa                                                        |
|    |                         |    | dicari.                                                     |
| R4 | Riwayat terbaru         | 9  | N riwayat terakhir, dari terbaru ke terlama (traversal      |
|    |                         |    | mundur lewat `tail` dan `prev`)                             |

## 5. Pembagian Tugas

|      Anggota    |                                        Tugas                                          |            File            |
|-----------------|---------------------------------------------------------------------------------------|----------------------------|
| Nurul Fitria    | Membuat menu utama dan routing (`MENU`, `tampilkan_menu`, `jeda`, `main`).            | `main.py`, `produk.py`     |
|                 | Membuat data store `daftar_produk`, struct `buat_produk`, fungsi `cari_index_by_kode` |                            |
|                 | dan `kode_sudah_ada`, serta Fitur 1 (`tambah_produk`)                                 |                            |
| Angga Faisal    | Membuat semua validasi input (`input_tidak_kosong`, `input_harga`, `input_stok`,      |                            |
|                 | `input_konfirmasi`). Membuat Fitur 4 (`update_stok`) dan Fitur 5 (`update_harga`)     | `validasi.py`, `update.py` |
| Raysah Naysila  | Membuat Fitur 6 (`hapus_produk`) dengan tampilan detail produk dan konfirmasi         |                            |
|                 | sebelum hapus. Menulis dokumentasi proyek                                             | `hapus.py`, `README.md`    |
| Nala Adyuta     | Membuat `format_rupiah`, `cetak_header`, `cetak_tabel`, dan Fitur 2                   |                            |
|                 | (`tampilkan_semua_produk`)                                                            | `tampilan.py`              |
| Ikhwan Nurhakim | Membuat Fitur 3: `cari_by_kode`, `cari_by_nama`, dan `cari_produk`                    | `pencarian.py`             |
# asd-project-toko-inventori-kelompok1

### Tahap 2

|     Anggota    |     File            |                    Tanggung jawab                    |
|----------------|---------------------|------------------------------------------------------|
| Ikhwan Nurhakim| `riwayat.py`,       | Class `Node` dan `LinkedListRiwayat` (Singly, lalu   |
|                | `catatan-tahap2.md` | upgrade ke Doubly dengan `prev` dan `tail`)          |
| Nurul Fitria   | `riwayat.py`,       | R1: `catat_riwayat()`, pencatatan di F1, menu 7, 8, 9|
|                | `produk.py`,        |                                                      |
|                |  `main.py`          |                                                      |
| Raysah Naysila | `update.py`,        | R1: pencatatan di F4, F5, F6                         |
|                |  `hapus.py`,        | R4`tampilkan_riwayat_terbaru()`                      |
|                | `riwayat_terbaru.py`|                                                      |
|   Nala Adyuta  | `tampilan.py`,      | R2: `tampilkan_semua_riwayat()` dan helper tabel     |
|                | `README.md`         | riwayat                                              |
|  Angga Faisal  | `pencarian.py`,     | R3: `tampilkan_riwayat_produk()`, validator          |
|                |  `validasi.py`      | `input_jumlah_riwayat()`, pengujian                  |

### Tahap 3: Undo (Stack)

| Menu | Fitur | Keterangan |
|---|---|---|
| - | U1 Stack | Class Stack buatan sendiri dengan push, pop, peek, is_empty, size |
| - | U2 Rekam aksi | Aksi yang berhasil direkam ke stack: TAMBAH, UBAH_STOK, UBAH_HARGA, HAPUS |
| 10 | U3 Undo aksi terakhir | Membatalkan satu aksi paling atas stack (urutan LIFO) |
| - | U4 Catat Undo ke riwayat | Tercatat sebagai UNDO (aksi yang dibatalkan) di R2, R3, dan R4 |
| 11 | U5 Lihat aksi terakhir | Menampilkan jumlah dan aksi teratas tanpa membatalkannya |

Catatan: Undo yang gagal (stack kosong) tidak dicatat di riwayat, dan produk yang dihapus kembali di posisi semula.

### Struktur File

```
main.py       # menu utama (menu 1 sampai 11)
produk.py     # data produk, fungsi inti tambah dan hapus, F1
tampilan.py   # tabel, format Rupiah, F2, tampilan riwayat
pencarian.py  # F3, R3
update.py     # F4, F5, fungsi inti ubah stok dan harga
hapus.py      # F6
validasi.py   # validasi input
riwayat.py    # Doubly Linked List, pencatatan riwayat
riwayat_terbaru.py  # R4
undo.py       # Stack, rekam undo, Undo, Lihat aksi terakhir
```

## 5. Pembagian Tugas

### Tahap 3: Undo (Stack)

| Anggota | Branch | Tugas | File |
|---|---|---|---|
| Ikhwan | u1-stack | U1 class Stack, U2 fungsi rekam_undo(), U5 Lihat aksi terakhir, kerangka undo_terakhir(), menu 10 dan 11, README | undo.py, main.py, README.md |
| Nurul | u2-tambah-hapus | U2 untuk F1 dan F6: fungsi inti tambah_inti, hapus_inti, sisip_inti, dan perekaman aksi TAMBAH dan HAPUS | produk.py, hapus.py |
| Raysah | u2-ubah | U2 untuk F4 dan F5: fungsi inti ubah_stok_inti, ubah_harga_inti, dan perekaman aksi UBAH_STOK dan UBAH_HARGA | update.py |
| Angga | u3-undo | U3 undo_terakhir() untuk empat jenis aksi | undo.py |
| Nala | u4-riwayat | U4 aksi UNDO dan atribut aksi_dibatalkan di riwayat, serta uji wajib (a sampai d) dan bukti | riwayat.py, tampilan.py |

## Catatan untuk Laporan Akhir (Tahap 3)

1. **Struktur data dan alasannya.** Undo memakai Stack (LIFO) karena aksi yang paling baru dilakukan harus dibatalkan terlebih dulu. Tiap elemen menyimpan aksi, kode produk, data untuk memulihkan, dan posisi (untuk HAPUS). Nilai lama disimpan, bukan salinan seluruh data.
2. **Alternatif yang tidak dipilih.** Queue (FIFO) akan membatalkan aksi paling lama terlebih dulu, sehingga data bisa salah. Riwayat Linked List tidak dipakai untuk stack karena riwayat hanya bertambah dan tidak boleh dihapus.
3. **Kompleksitas.** push, pop, peek, is_empty, dan size semuanya O(1) karena hanya menyentuh ujung list.
4. **Kendala dan solusinya.** Impor melingkar antara undo.py, produk.py, dan tampilan.py, diatasi dengan menunda impor di dalam fungsi.
5. **Bukti.** 
| Bukti | Link commit atau screenshot |
|---|---|
| U1: riwayat tercatat setelah F1, F4, F5, F6 | `https://github.com/nurulfitria07/asd-project-toko-inventori-kelompok1/commit/a9f046e5f341708a0a4e071ace05be437646f020` |
| U2: tampil semua riwayat dan ringkasan | `https://github.com/nurulfitria07/asd-project-toko-inventori-kelompok1/commit/c092c052a183d723a85a00bcdd237b1f581f6970` |
| U3: riwayat per produk (termasuk produk yang sudah dihapus) | `https://github.com/nurulfitria07/asd-project-toko-inventori-kelompok1/commit/a6a6dab242d8612468081cb121dd1b2c3f7402a1` |
| U4: N riwayat terbaru | `https://github.com/nurulfitria07/asd-project-toko-inventori-kelompok1/commit/e4fe455485457e525b1d3781b09200b744cb7d46` |
| U5: Lihat aksi terakhir | `https://github.com/nurulfitria07/asd-project-toko-inventori-kelompok1/commit/6ba9925bcc048867d67462c8ab698222fcef22c3` |

## Deskripsi Sistem (Tahap 4)

Pada Tahap 4, sistem dilengkapi antrean checkout. Pelanggan mendaftar bersama
keranjang belanjanya dan dilayani sesuai urutan datang (FIFO) memakai Queue
buatan sendiri (antrean.py). Saat pelanggan terdepan dilayani, seluruh keranjang
diperiksa terhadap data produk saat itu, stok dikurangi, setiap produk yang dibeli
dicatat ke riwayat sebagai aksi CHECKOUT, dan stack undo dikosongkan karena
checkout adalah titik final.

### Tahap 4: Antrean Checkout (Queue)

| Kode | Fitur | Menu | Keterangan |
|------|-------|------|------------|
| Q1 | Queue | - | Class Queue buatan sendiri: enqueue, dequeue, front, is_empty, size, dan to_list (salinan untuk menampilkan). dequeue dan front pada antrean kosong mengembalikan None. |
| Q2 | Masuk antrean | 12 | Pelanggan mendaftar dengan nama dan keranjang (kode produk dan jumlah). Nama tidak boleh kosong, keranjang minimal satu produk, produk harus ada, tidak boleh dobel, dan jumlah tidak boleh melebihi stok saat mendaftar. Nomor antrean naik hanya jika pendaftaran berhasil. |
| Q3 | Layani pelanggan terdepan | 13 | Pelanggan dilihat dengan front(), seluruh keranjang diperiksa (putaran 1), operator mengonfirmasi, lalu stok dikurangi (putaran 2). Jika ada satu item bermasalah, transaksi gagal seluruhnya dan pelanggan dikeluarkan. Jawaban n membuat pelanggan tetap di depan. |
| Q4 | Catat CHECKOUT ke riwayat | - | Satu catatan CHECKOUT per jenis produk di keranjang, berisi stok sebelum dan sesudah. Ikut dihitung di ringkasan menu 7. |
| Q5 | Kosongkan stack undo | - | Setelah checkout berhasil, kosongkan_undo() mengosongkan stack undo sehingga aksi sebelumnya tidak dapat di-Undo lagi. |
| Q6 | Lihat antrean | 14 | Menampilkan semua pelanggan yang menunggu dari yang terdepan, tanpa mengubah antrean (memakai to_list() dan `front()). |

## Pembagian Tugas (Tahap 4)

| Anggota | Branch | File | Tanggung jawab |
|---------|--------|------|----------------|
| Ikhwan Nurhakim Pratidina | q1-queue | antrean.py (Bagian 1), main.py, README.md | Q1 class Queue dan antrean global, kerangka antrean.py, menu 12, 13, 14, README |
| Nurul Fitria | q2-masuk | antrean.py (Bagian 2), validasi.py | Q2 masuk_antrean() dan validator input_jumlah_item() |
| Raysah Naysila Ulima Bahri | q5-q6 | antrean.py (Bagian 3), undo.py | Q5 kosongkan_undo(), Q6 lihat_antrean(), tampilan keranjang |
| Angga Faisal Abi | q3-layani | antrean.py (Bagian 4) | Q3 layani_terdepan(): pemeriksaan dua putaran, pengurangan stok, pencatatan riwayat, dan pengosongan undo |
| Nala Adyuta Insani | q4-checkout | riwayat.py | Q4 aksi CHECKOUT di riwayat, uji wajib a sampai e, dan screenshot |

## Struktur Folder (tahap 4)

├── main.py              # menu utama (0-14) dan routing ke fitur
├── produk.py            # data produk (Array of Struct), F1 Tambah Produk, fungsi inti data
├── validasi.py          # semua validasi input
├── update.py            # F4 Update Stok, F5 Update Harga, fungsi inti pengubah data
├── hapus.py             # F6 Hapus Produk
├── tampilan.py          # format rupiah, tabel, F2 Tampil Semua Produk, tampilan riwayat (R2)
├── pencarian.py         # F3 Cari Produk, R3 Riwayat per Produk
├── riwayat.py           # Tahap 2: Doubly Linked List dan pencatatan riwayat (R1)
├── riwayat_terbaru.py   # Tahap 2: R4 Riwayat Terbaru
├── undo.py              # Tahap 3: Stack dan fitur Undo (U1 sampai U5)
├── antrean.py           # Tahap 4: Queue dan antrean checkout (Q1 sampai Q6)
└── README.md            # dokumentasi repository

### 1. Struktur data dan alasannya (Ikhwan)

Antrean checkout memakai Queue (FIFO) buatan sendiri (Queue di antrean.py,
dengan deque sebagai wadah di dalam class). Pelanggan yang mendaftar lebih dulu harus
dilayani lebih dulu, sehingga penambahan dilakukan di belakang (enqueue) dan
pengambilan di depan (dequeue). Satu pelanggan disimpan sebagai satu dict berisi
no_antrean, nama_pelanggan, dan keranjang. Keranjang hanya menyimpan kode produk
dan jumlah. Harga dan stok selalu dibaca dari data produk saat pelanggan dilayani,
sehingga mengikuti perubahan yang terjadi selama pelanggan menunggu. Nomor antrean naik
hanya jika pendaftaran berhasil dan tidak dipakai ulang walau antrean sudah kosong.

### 2. Alternatif yang tidak dipilih (Raysah)

Stack (LIFO) akan melayani pelanggan yang datang paling akhir lebih dulu, sehingga tidak
adil bagi yang sudah menunggu lama. Mengambil pelanggan dari riwayat Linked List juga
tidak sesuai, karena riwayat adalah catatan yang hanya bertambah dan tidak boleh
dihapus, sedangkan pelanggan yang selesai dilayani harus keluar dari antrean. List
Python dengan pop(0) bisa meniru antrean, tetapi pengambilan di depan memakan O(n)
karena elemen lain digeser, sedangkan deque.popleft() O(1).

### 3. Kompleksitas operasi / Big O (Angga)

n adalah jumlah pelanggan di antrean, k jumlah jenis produk di satu keranjang, dan
p jumlah produk di daftar_produk.

| Operasi | Kompleksitas |
|---|---|
| enqueue, dequeue, front, is_empty, size | O(1) |
| to_list()` | O(n), karena menyalin seluruh isi antrean untuk ditampilkan |
| masuk_antrean() | O(k · p): tiap produk di keranjang dicari berurutan di daftar_produk |
| layani_terdepan() | O(k · p): dua putaran atas keranjang, tiap item mencari produk berurutan |
| lihat_antrean() | O(n · k): menelusuri tiap pelanggan dan menjumlahkan isi keranjangnya |