Proyek: Sistem Manajemen Toko / Inventori (Tema 1)
Mata Kuliah: Algoritma dan Struktur Data
Kelompok: 1

1. Struktur data dan alasannya (Nurul Fitria)
Riwayat disimpan dalam Doubly Linked List buatan sendiri di riwayat.py.
Setiap node menyimpan satu dict riwayat (no_urut, aksi, kode_produk,
nama_produk, nilai_lama, nilai_baru, waktu) serta penunjuk prev dan next.
List memiliki penunjuk head (riwayat terlama), tail (riwayat terbaru), dan jumlah.

Alasan memilih linked list:
- Riwayat hanya bertambah di akhir dan tidak pernah diubah atau dihapus, sehingga
  jumlahnya tidak bisa diperkirakan di awal.
- Riwayat jarang diakses lewat nomor urut. Kebutuhan utamanya menelusuri dari awal
  (R2 dan R3) atau dari akhir (R4).
- Pointer prev dan tail membuat penelusuran dari riwayat terbaru (R4) langsung
  dimulai dari ujung list tanpa melewati seluruh catatan.

Alasan Doubly dibanding Singly:
Versi awal kami memakai Singly tanpa tail, sehingga setiap pencatatan riwayat
harus berjalan dari head ke node terakhir dan R4 harus menelusuri seluruh list.
Setelah di-upgrade ke Doubly dengan tail, pencatatan menjadi O(1) dan R4 cukup
mundur dari tail lewat prev. Tambahan memori satu penunjuk per node sepadan
dengan keuntungan tersebut.

---

2. Alternatif yang tidak dipilih (Raysah Naysila Ulima Bahri)
Alternatif utama adalah list Python biasa. Perlu dicatat bahwa append() pada list
Python juga efisien untuk menambah di akhir, sehingga alasan tidak memilihnya bukan
karena lambat, melainkan:

- Ketentuan Addendum 2 meminta struktur data buatan sendiri dan melarang list,
  deque, atau dict bawaan untuk menyimpan rantai riwayat.
- Tujuan pembelajaran Tahap 2 adalah memahami node dan pointer.
- List Python membutuhkan blok memori berurutan dan sesekali menyalin ulang isinya
  saat kapasitas penuh, sedangkan linked list tidak pernah memindahkan node lama.

Kelemahan linked list yang perlu diakui: tidak bisa mengakses elemen lewat indeks
secara langsung, dan setiap node memakai memori tambahan untuk penunjuk.

Alternatif lain yang dipertimbangkan:
- Singly dengan tail: tambah di akhir O(1), tetapi R4 tetap tidak bisa mundur
  dari ujung.
- collections.deque: efisien, tetapi dilarang Addendum 2 dan tidak melatih
  pemahaman node dan pointer.

3. Kompleksitas operasi / Big O (Ikhwan Nurhakim Pratidina)
n adalah jumlah riwayat, N adalah jumlah riwayat yang diminta pada R4.

| Operasi | Singly (tanpa tail) | Doubly (dengan tail) |
|---|---|---|
| Catat riwayat (insert_akhir) | O(n), harus berjalan dari head ke node terakhir | O(1), langsung lewat tail |
| Tampilkan semua (R2) | O(n) | O(n) |
| Riwayat per produk (R3) | O(n) | O(n) |
| N riwayat terbaru (R4) | O(n), harus menelusuri sampai ujung | O(N), mulai dari tail lalu mundur lewat prev |
| Memori | O(n) | O(n), dengan penunjuk prev tambahan per node |

Pengamatan pengujian:
Pada data riwayat yang banyak, pencatatan di Singly makin lambat seiring bertambahnya
data, sedangkan di Doubly relatif tetap. R4 juga jauh lebih cepat di Doubly karena
hanya menyentuh N node dari tail. R2 dan R3 sebanding di kedua versi (O(n)).

4. Kendala dan solusinya (Nala Adyuta Insani)
cara mengatasinya. Contoh bentuk isian:

| Kendala | Cara mengatasi |
|---|---|
| Setelah upgrade ke Doubly, prev tidak tersambung di insert_akhir (riwayat.py), sehingga penelusuran mundur dari tail berhenti di tengah. | Urutan pointer diperbaiki (node_baru.prev = tail, lalu tail.next = node_baru, lalu update tail), termasuk kasus list kosong, lalu diuji ulang. |
| Riwayat tercatat padahal aksi gagal atau dibatalkan. | Pemanggilan pencatatan dipindah ke akhir fungsi, hanya dijalankan setelah aksi berhasil. |

5. Bukti (Angga Faisal Abi)

| Bukti | Link commit atau screenshot |
|---|---|
| R1: riwayat tercatat setelah F1, F4, F5, F6 | `https://github.com/nurulfitria07/asd-project-toko-inventori-kelompok1/commit/ddfaa7770928c76d2977774d8b9102dada3cae19` |
| R2: tampil semua riwayat dan ringkasan | `https://github.com/nurulfitria07/asd-project-toko-inventori-kelompok1/commit/7b9b0b0437dfe0cf8837577385ee7c9c43313e8b` |
| R3: riwayat per produk (termasuk produk yang sudah dihapus) | `https://github.com/nurulfitria07/asd-project-toko-inventori-kelompok1/commit/aa40e0a3ad2a2cd2e96e1317ffd0f8abf503f5cd` |
| R4: N riwayat terbaru | `https://github.com/nurulfitria07/asd-project-toko-inventori-kelompok1/commit/615e59e503ddc7331ee3d9871d5ac98bb74f7496` |
| Upgrade Singly ke Doubly | `https://github.com/nurulfitria07/asd-project-toko-inventori-kelompok1/commit/0abcc9ef78debfb20e6a6f26b3a4a961c0702de5` |
| Riwayat tidak tercatat saat aksi gagal atau dibatalkan | `https://github.com/nurulfitria07/asd-project-toko-inventori-kelompok1/commit/aa40e0a3ad2a2cd2e96e1317ffd0f8abf503f5cd` |