# SIMULASI LAYANAN CHATGPT (paradigma fungsional)
#
# ASUMSI KELOMPOK (alasan; bukti ada pada bagian "UJI ASUMSI")
#   A1. Waktu berupa jam bulat; 1 bulan = 720 jam (30 hari) = 144 periode.
#       Alasan: tanpa tanggal kalender, panjang bulan harus tetap agar konsisten.
#   A2. Periode berjalan otomatis walaupun tidak ada chat.
#       Alasan: periode dimulai sejak pendaftaran atau pemulihan kuota,
#       bukan sejak chat pertama.
#   A3. Hitungan bulan dimulai saat daftar dan diulang saat ganti paket.
#       Alasan: paket bayar berlaku satu bulan sejak aktivasi, dan hanya
#       bulan yang penuh memakai paket gratis yang dihitung.
#   A4. Redeem kupon reset tidak mengubah hitungan bulan.
#       Alasan: kupon reset hanya memulihkan kuota dan periode, sehingga
#       tidak boleh memperpanjang masa paket.
#   A5. Jika akhir periode dan akhir bulan bersamaan, periode diproses dahulu.
#       Alasan: periode tersebut sudah selesai penuh sehingga tetap dihitung.
#   A6. Satu kali maju waktu dibatasi 0..72000 jam (100 bulan).
#       Alasan: waktu tidak dapat mundur, dan rekursi per bulan harus terbatas.
#   A7. Identitas kosong ditolak. Alasan: identitas harus dapat membedakan akun.
#   A8. Riwayat hanya mencatat chat yang berhasil dan tetap tersimpan saat
#       ganti paket. Alasan: operasi yang ditolak tidak mengubah akun.
#   A9. Nama paket selain "gratis" dan "bayar" ditolak.
#       Alasan: layanan hanya memiliki dua paket.
#   A10. Pindah ke paket gratis tidak memeriksa nominal maupun status.
#       Alasan: paket gratis tidak memerlukan pembayaran.

# DEFINISI TYPE
#   Data disusun sebagai list of list. List tidak pernah diubah: tidak memakai
#   append maupun penggantian elemen; setiap perubahan membentuk list baru.
#   type Periode : <j: integer 0..4, r: integer 0..4>
#   type Bulan : <j: integer 0..719, r: integer 0..4>
#   type Kupon : <aktivasi: 0..1, total: 0..5, reset: 0..5>
#   type Chat : <n: integer>0, biaya: integer>0>
#   type Riwayat : list of Chat
#   type Akun : <id: string, paket: "gratis"|"bayar", kuota: integer>=0,
#                periode: Periode, bulan: Bulan, kupon: Kupon, riwayat: Riwayat>
#   type Database : list of Akun, [] adalah database kosong
#   type Struk : <berhasil: boolean, alasan: string, data: Akun|Database, keluaran: string>

# ============ BAGIAN 1: KONSTRUKTOR ============

# DEFINISI DAN SPESIFIKASI
#   make_periode : 2 integer -> Periode
#   make_periode(jam, rangkaian) : membentuk Periode dari jam berjalan dan rangkaian reset
# REALISASI
def make_periode(jam, rangkaian):
    return [jam, rangkaian]

# DEFINISI DAN SPESIFIKASI
#   make_bulan : 2 integer -> Bulan
#   make_bulan(jam, rangkaian) : membentuk Bulan dari jam berjalan dan rangkaian gratis
# REALISASI
def make_bulan(jam, rangkaian):
    return [jam, rangkaian]

# DEFINISI DAN SPESIFIKASI
#   make_kupon : 3 integer -> Kupon
#   make_kupon(aktivasi, total, reset) : membentuk Kupon dari aktivasi, total aktivasi, dan reset
# REALISASI
def make_kupon(aktivasi, total, reset):
    return [aktivasi, total, reset]

# DEFINISI DAN SPESIFIKASI
#   make_akun : <id, paket, kuota, periode, bulan, kupon, riwayat> -> Akun
#   make_akun(ident, pkt, sisa, per, bln, kpn, rwy) : membentuk Akun dari komponennya
# REALISASI
def make_akun(ident, pkt, sisa, per, bln, kpn, rwy):
    return [ident, pkt, sisa, per, bln, kpn, rwy]

# DEFINISI DAN SPESIFIKASI
#   make_struk : boolean, string, (Akun atau Database), string -> Struk
#   make_struk(ok, sebab, isi, jawab) : membentuk Struk hasil operasi
# REALISASI
def make_struk(ok, sebab, isi, jawab):
    return [ok, sebab, isi, jawab]

# ============ BAGIAN 2: SELEKTOR ============

# DEFINISI DAN SPESIFIKASI
#   jam_periode : Periode -> integer
#   jam_periode(p) : jam berjalan pada periode p
# REALISASI
def jam_periode(p):
    return p[0]

# DEFINISI DAN SPESIFIKASI
#   rangkaian_reset : Periode -> integer
#   rangkaian_reset(p) : banyak periode berturut-turut yang kuotanya tersisa
# REALISASI
def rangkaian_reset(p):
    return p[1]

# DEFINISI DAN SPESIFIKASI
#   jam_bulan : Bulan -> integer
#   jam_bulan(b) : jam berjalan pada bulan b
# REALISASI
def jam_bulan(b):
    return b[0]

# DEFINISI DAN SPESIFIKASI
#   rangkaian_gratis : Bulan -> integer
#   rangkaian_gratis(b) : banyak bulan gratis berturut-turut
# REALISASI
def rangkaian_gratis(b):
    return b[1]

# DEFINISI DAN SPESIFIKASI
#   kupon_aktivasi : Kupon -> integer
#   kupon_aktivasi(k) : banyak kupon aktivasi tersimpan
# REALISASI
def kupon_aktivasi(k):
    return k[0]

# DEFINISI DAN SPESIFIKASI
#   total_aktivasi : Kupon -> integer
#   total_aktivasi(k) : total kupon aktivasi yang pernah diberikan
# REALISASI
def total_aktivasi(k):
    return k[1]

# DEFINISI DAN SPESIFIKASI
#   kupon_reset : Kupon -> integer
#   kupon_reset(k) : banyak kupon reset tersimpan
# REALISASI
def kupon_reset(k):
    return k[2]

# DEFINISI DAN SPESIFIKASI
#   id_akun : Akun -> string
#   id_akun(a) : identitas akun
# REALISASI
def id_akun(a):
    return a[0]

# DEFINISI DAN SPESIFIKASI
#   paket : Akun -> string
#   paket(a) : nama paket aktif
# REALISASI
def paket(a):
    return a[1]

# DEFINISI DAN SPESIFIKASI
#   kuota : Akun -> integer
#   kuota(a) : sisa kuota
# REALISASI
def kuota(a):
    return a[2]

# DEFINISI DAN SPESIFIKASI
#   periode : Akun -> Periode
#   periode(a) : keadaan periode akun
# REALISASI
def periode(a):
    return a[3]

# DEFINISI DAN SPESIFIKASI
#   bulan : Akun -> Bulan
#   bulan(a) : keadaan bulan akun
# REALISASI
def bulan(a):
    return a[4]

# DEFINISI DAN SPESIFIKASI
#   kupon : Akun -> Kupon
#   kupon(a) : simpanan kupon akun
# REALISASI
def kupon(a):
    return a[5]

# DEFINISI DAN SPESIFIKASI
#   riwayat : Akun -> list
#   riwayat(a) : riwayat chat, tiap elemen <panjang, biaya>
# REALISASI
def riwayat(a):
    return a[6]

# DEFINISI DAN SPESIFIKASI
#   berhasil : Struk -> boolean
#   berhasil(s) : True jika operasi berhasil
# REALISASI
def berhasil(s):
    return s[0]

# DEFINISI DAN SPESIFIKASI
#   alasan : Struk -> string
#   alasan(s) : alasan penolakan, kosong jika berhasil
# REALISASI
def alasan(s):
    return s[1]

# DEFINISI DAN SPESIFIKASI
#   data : Struk -> Akun atau Database
#   data(s) : data setelah operasi; data lama jika ditolak
# REALISASI
def data(s):
    return s[2]

# DEFINISI DAN SPESIFIKASI
#   keluaran : Struk -> string
#   keluaran(s) : jawaban layanan
# REALISASI
def keluaran(s):
    return s[3]

# ============ BAGIAN 3: PREDIKAT, FUNGSI ANTARA, OPERASI ============

# --- PREDIKAT ---
# DEFINISI DAN SPESIFIKASI
#   is_gratis : Akun -> boolean
#   is_gratis(a) : True jika paket akun gratis
# REALISASI
def is_gratis(a):
    return paket(a) == "gratis"

# DEFINISI DAN SPESIFIKASI
#   is_id_terpakai : Database, string -> boolean
#   is_id_terpakai(db, ident) : True jika ident sudah ada di db (rekursif)
# REALISASI
def is_id_terpakai(db, ident):
    if db == []:
        return False
    elif id_akun(db[0]) == ident:
        return True
    else:
        return is_id_terpakai(db[1:], ident)

# DEFINISI DAN SPESIFIKASI
#   is_bayar_sah : integer, string -> boolean
#   is_bayar_sah(nominal, status) : True jika nominal 500000 dan status "berhasil"
# REALISASI
def is_bayar_sah(nominal, status):
    return nominal == 500000 and status == "berhasil"

# --- FUNGSI ANTARA ---
# DEFINISI DAN SPESIFIKASI
#   batas_kuota : string -> integer
#   batas_kuota(nama_paket) : kuota penuh suatu paket
# REALISASI
def batas_kuota(nama_paket):
    return 1000 if nama_paket == "gratis" else 100000

# DEFINISI DAN SPESIFIKASI
#   minimum : 2 integer -> integer
#   minimum(x, y) : nilai terkecil dari x dan y
# REALISASI
def minimum(x, y):
    return x if x < y else y

# DEFINISI DAN SPESIFIKASI
#   panjang : string -> integer
#   panjang(s) : banyak karakter s (rekursif)
# REALISASI
def panjang(s):
    if s == "":
        return 0
    elif s[1:] == "":
        return 1
    else:
        return panjang(s[::2]) + panjang(s[1::2])

# DEFINISI DAN SPESIFIKASI
#   terima : Akun, string -> Struk
#   terima(a, keluar) : struk operasi akun yang berhasil
# REALISASI
def terima(a, keluar):
    return make_struk(True, "", a, keluar)

# DEFINISI DAN SPESIFIKASI
#   tolak : string, (Akun atau Database) -> Struk
#   tolak(sebab, semula) : struk penolakan tanpa perubahan data
# REALISASI
def tolak(sebab, semula):
    return make_struk(False, sebab, semula, "")

# DEFINISI DAN SPESIFIKASI
#   akun_baru : string -> Akun
#   akun_baru(ident) : akun gratis dengan keadaan awal; prasyarat: ident tidak kosong
# REALISASI
def akun_baru(ident):
    return make_akun(ident, "gratis", 1000, make_periode(0, 0),
                     make_bulan(0, 0), make_kupon(0, 0, 0), [])

# DEFINISI DAN SPESIFIKASI
#   mulai_paket : Akun, string, Kupon -> Akun
#   mulai_paket(a, nama_paket, kupon_baru) : akun dengan paket baru, kuota penuh, periode dan jam bulan diulang
# REALISASI
def mulai_paket(a, nama_paket, kupon_baru):
    return make_akun(
        id_akun(a), nama_paket, batas_kuota(nama_paket),
        make_periode(0, 0),
        make_bulan(0, 0 if nama_paket == "bayar" else rangkaian_gratis(bulan(a))),
        kupon_baru, riwayat(a))

# DEFINISI DAN SPESIFIKASI
#   hitung_rangkaian : Akun, integer>=1 -> integer
#   hitung_rangkaian(a, selesai) : rangkaian periode bersisa kuota setelah sejumlah periode selesai; periode pertama yang kuotanya habis memutus rangkaian
# REALISASI
def hitung_rangkaian(a, selesai):
    if kuota(a) == 0:
        return selesai - 1
    else:
        return rangkaian_reset(periode(a)) + selesai

# DEFINISI DAN SPESIFIKASI
#   lewati : Akun, integer -> Akun
#   lewati(a, t) : akun setelah t jam; prasyarat: 0 <= t <= 720 - jam_bulan(bulan(a)).
#                  Tepat di akhir bulan, jam bulan kembali 0
# REALISASI
def lewati(a, t):
    if jam_periode(periode(a)) + t < 5:
        return make_akun(
            id_akun(a), paket(a), kuota(a),
            make_periode(jam_periode(periode(a)) + t,
                         rangkaian_reset(periode(a))),
            make_bulan((jam_bulan(bulan(a)) + t) % 720, rangkaian_gratis(bulan(a))),
            kupon(a), riwayat(a))
    else:
        return make_akun(
            id_akun(a), paket(a), batas_kuota(paket(a)),
            make_periode(
                (jam_periode(periode(a)) + t) % 5,
                hitung_rangkaian(a, (jam_periode(periode(a)) + t) // 5) % 5),
            make_bulan((jam_bulan(bulan(a)) + t) % 720, rangkaian_gratis(bulan(a))),
            make_kupon(
                kupon_aktivasi(kupon(a)), total_aktivasi(kupon(a)),
                minimum(5, kupon_reset(kupon(a)) + hitung_rangkaian(
                    a, (jam_periode(periode(a)) + t) // 5) // 5)),
            riwayat(a))

# DEFINISI DAN SPESIFIKASI
#   is_dapat_aktivasi : Akun -> boolean
#   is_dapat_aktivasi(a) : True jika bulan gratis yang selesai ini menghasilkan kupon aktivasi
# REALISASI
def is_dapat_aktivasi(a):
    return (rangkaian_gratis(bulan(a)) == 4
            and kupon_aktivasi(kupon(a)) == 0
            and total_aktivasi(kupon(a)) < 5)

# DEFINISI DAN SPESIFIKASI
#   akhir_bulan_gratis : Akun -> Akun
#   akhir_bulan_gratis(a) : akun setelah satu bulan gratis selesai, termasuk bonus kupon aktivasi
# REALISASI
def akhir_bulan_gratis(a):
    return make_akun(
        id_akun(a), "gratis", 1000, make_periode(0, 0),
        make_bulan(0, (rangkaian_gratis(bulan(a)) + 1) % 5),
        make_kupon(1, total_aktivasi(kupon(a)) + 1, kupon_reset(kupon(a)))
        if is_dapat_aktivasi(a) else kupon(a),
        riwayat(a))

# DEFINISI DAN SPESIFIKASI
#   akhir_bulan : Akun -> Akun
#   akhir_bulan(a) : akun setelah bulan berjalan selesai
# REALISASI
def akhir_bulan(a):
    if is_gratis(a):
        return akhir_bulan_gratis(a)
    else:
        return mulai_paket(a, "gratis", kupon(a))

# DEFINISI DAN SPESIFIKASI
#   jalankan_waktu : Akun, integer -> Akun
#   jalankan_waktu(a, t) : akun setelah t jam, diproses per batas bulan (rekursif);
#                          prasyarat: t >= 0
# REALISASI
def jalankan_waktu(a, t):
    if t < 720 - jam_bulan(bulan(a)):
        return lewati(a, t)
    else:
        return jalankan_waktu(
            akhir_bulan(lewati(a, 720 - jam_bulan(bulan(a)))),
            t - (720 - jam_bulan(bulan(a))))

# --- OPERASI ---
# DEFINISI DAN SPESIFIKASI
#   daftar : Database, string -> Struk
#   daftar(db, ident) : mendaftarkan ident baru ke database
# REALISASI
def daftar(db, ident):
    if ident == "":
        return tolak("identitas kosong", db)
    elif is_id_terpakai(db, ident):
        return tolak("identitas sudah digunakan", db)
    else:
        return make_struk(True, "", db + [akun_baru(ident)], akun_baru(ident))

# DEFINISI DAN SPESIFIKASI
#   cari_akun : Database, string -> Akun
#   cari_akun(db, ident) : akun beridentitas ident; prasyarat: ident terdaftar (rekursif)
# REALISASI
def cari_akun(db, ident):
    if id_akun(db[0]) == ident:
        return db[0]
    else:
        return cari_akun(db[1:], ident)

# DEFINISI DAN SPESIFIKASI
#   simpan_akun : Database, Akun -> Database
#   simpan_akun(db, a) : database dengan akun ber-id sama diganti a (rekursif)
# REALISASI
def simpan_akun(db, a):
    if db == []:
        return []
    elif id_akun(db[0]) == id_akun(a):
        return [a] + db[1:]
    else:
        return [db[0]] + simpan_akun(db[1:], a)

# DEFINISI DAN SPESIFIKASI
#   ganti_paket : Akun, string, integer, string -> Struk
#   ganti_paket(a, tujuan, nominal, status) : mengganti paket; ke bayar memerlukan pembayaran sah
# REALISASI
def ganti_paket(a, tujuan, nominal, status):
    if tujuan != "gratis" and tujuan != "bayar":
        return tolak("paket tidak dikenal", a)
    elif tujuan == paket(a):
        return tolak("paket sedang aktif", a)
    elif tujuan == "gratis":
        return terima(mulai_paket(a, "gratis", kupon(a)), "")
    elif not is_bayar_sah(nominal, status):
        return tolak("pembayaran tidak sah", a)
    else:
        return terima(mulai_paket(a, "bayar", kupon(a)), "")

# DEFINISI DAN SPESIFIKASI
#   proses_chat : Akun, integer>=0 -> Struk
#   proses_chat(a, n) : memproses chat sepanjang n karakter
# REALISASI
def proses_chat(a, n):
    if n == 0:
        return tolak("pesan kosong", a)
    elif 5 * n > kuota(a):
        return tolak("kuota tidak cukup", a)
    else:
        return terima(
            make_akun(
                id_akun(a), paket(a), kuota(a) - 5 * n, periode(a),
                bulan(a), kupon(a), riwayat(a) + [[n, 5 * n]]),
            "#" * (4 * n))

# DEFINISI DAN SPESIFIKASI
#   kirim_chat : Akun, string -> Struk
#   kirim_chat(a, pesan) : memproses chat; biaya 5 per karakter, jawaban 4 kali panjang
# REALISASI
def kirim_chat(a, pesan):
    return proses_chat(a, panjang(pesan))

# DEFINISI DAN SPESIFIKASI
#   redeem_aktivasi : Akun -> Struk
#   redeem_aktivasi(a) : memakai kupon aktivasi untuk satu bulan paket bayar
# REALISASI
def redeem_aktivasi(a):
    if not is_gratis(a):
        return tolak("paket berbayar masih aktif", a)
    elif kupon_aktivasi(kupon(a)) == 0:
        return tolak("tidak punya kupon aktivasi", a)
    else:
        return terima(
            mulai_paket(a, "bayar", make_kupon(
                0, total_aktivasi(kupon(a)), kupon_reset(kupon(a)))), "")

# DEFINISI DAN SPESIFIKASI
#   redeem_reset : Akun -> Struk
#   redeem_reset(a) : memakai kupon reset untuk memulihkan kuota
# REALISASI
def redeem_reset(a):
    if kupon_reset(kupon(a)) == 0:
        return tolak("tidak punya kupon reset", a)
    elif kuota(a) == batas_kuota(paket(a)):
        return tolak("kuota masih penuh", a)
    else:
        return terima(
            make_akun(
                id_akun(a), paket(a), batas_kuota(paket(a)),
                make_periode(0, 0), bulan(a),
                make_kupon(kupon_aktivasi(kupon(a)), total_aktivasi(kupon(a)),
                           kupon_reset(kupon(a)) - 1),
                riwayat(a)), "")

# DEFINISI DAN SPESIFIKASI
#   maju_waktu : Akun, integer -> Struk
#   maju_waktu(a, jam) : memajukan waktu 0..72000 jam
# REALISASI
def maju_waktu(a, jam):
    if jam < 0 or jam > 72000:
        return tolak("jam di luar 0..72000", a)
    else:
        return terima(jalankan_waktu(a, jam), "")

# ===================== APLIKASI =====================
# Bagian uji otomatis: setiap baris print harus mencetak True.
# Bagian laporan skenario (paling bawah) menampilkan hasil tiga variasi input.

# ---------- DATA UJI ----------
# DEFINISI DAN SPESIFIKASI
#   baru : -> Akun
#   baru() : akun gratis "sari" yang baru terdaftar
# REALISASI
def baru():
    return akun_baru("sari")

# DEFINISI DAN SPESIFIKASI
#   bayar : -> Akun
#   bayar() : akun "sari" yang baru mengaktifkan paket bayar
# REALISASI
def bayar():
    return data(ganti_paket(baru(), "bayar", 500000, "berhasil"))

# DEFINISI DAN SPESIFIKASI
#   habis : -> Akun
#   habis() : akun "sari" yang kuota gratisnya sudah habis
# REALISASI
def habis():
    return data(proses_chat(baru(), 200))

# DEFINISI DAN SPESIFIKASI
#   lama : integer 0..72000 -> Akun
#   lama(t) : akun "sari" setelah t jam sejak terdaftar
# REALISASI
def lama(t):
    return data(maju_waktu(baru(), t))

# DEFINISI DAN SPESIFIKASI
#   dua : -> Database
#   dua() : database berisi akun "sari" dan "budi"
# REALISASI
def dua():
    return data(daftar(data(daftar([], "sari")), "budi"))

# DEFINISI DAN SPESIFIKASI
#   pakai_berulang : Akun, integer>=0 -> Akun
#   pakai_berulang(a, n) : n kali menunggu 5 bulan, redeem aktivasi, lalu kembali gratis (rekursif)
# REALISASI
def pakai_berulang(a, n):
    if n == 0:
        return a
    else:
        return pakai_berulang(
            data(ganti_paket(
                data(redeem_aktivasi(data(maju_waktu(a, 3600)))),
                "gratis", 0, "")),
            n - 1)


# ===================== FUNGSI LAPORAN =====================

# DEFINISI DAN SPESIFIKASI
#   angka_ke_teks : integer>=0 -> string
#   angka_ke_teks(n) : bentuk teks dari bilangan n (rekursif)
# REALISASI
def angka_ke_teks(n):
    if n < 10:
        return "0123456789"[n]
    else:
        return angka_ke_teks(n // 10) + "0123456789"[n % 10]

# DEFINISI DAN SPESIFIKASI
#   banyak_akun : Database -> integer>=0
#   banyak_akun(db) : banyak akun pada db (rekursif)
# REALISASI
def banyak_akun(db):
    if db == []:
        return 0
    else:
        return 1 + banyak_akun(db[1:])

# DEFINISI DAN SPESIFIKASI
#   batang : integer>=0, integer>0 -> string
#   batang(sisa, penuh) : batang 20 kotak yang menggambarkan sisa kuota; prasyarat: sisa <= penuh
# REALISASI
def batang(sisa, penuh):
    return "#" * (sisa * 20 // penuh) + "." * (20 - sisa * 20 // penuh)

# DEFINISI DAN SPESIFIKASI
#   judul : string -> string
#   judul(teks) : judul bagian berbingkai
# REALISASI
def judul(teks):
    return "\n+" + "~" * 54 + "+\n|  " + teks + "\n+" + "~" * 54 + "+"

# DEFINISI DAN SPESIFIKASI
#   teks_status : boolean -> string
#   teks_status(ok) : keterangan diterima atau ditolak
# REALISASI
def teks_status(ok):
    if ok:
        return "DITERIMA"
    else:
        return "DITOLAK"

# DEFINISI DAN SPESIFIKASI
#   rincian_akun : Akun -> string
#   rincian_akun(a) : ringkasan paket, kuota, dan kupon akun
# REALISASI
def rincian_akun(a):
    return ("   Paket  : " + paket(a)
            + "\n   Kuota  : [" + batang(kuota(a), batas_kuota(paket(a))) + "] "
            + angka_ke_teks(kuota(a))
            + "\n   Kupon  : aktivasi " + angka_ke_teks(kupon_aktivasi(kupon(a)))
            + ", reset " + angka_ke_teks(kupon_reset(kupon(a))))

# DEFINISI DAN SPESIFIKASI
#   rincian_db : Database -> string
#   rincian_db(db) : ringkasan banyak akun terdaftar
# REALISASI
def rincian_db(db):
    return "   Akun terdaftar : " + angka_ke_teks(banyak_akun(db))

# DEFINISI DAN SPESIFIKASI
#   laporan : string, Struk, string -> string
#   laporan(kasus, s, rincian) : laporan satu kasus: status, alasan jika ditolak, dan rincian data
# REALISASI
def laporan(kasus, s, rincian):
    if berhasil(s):
        return "\n> " + kasus + "\n   Status : " + teks_status(True) + "\n" + rincian
    else:
        return ("\n> " + kasus + "\n   Status : " + teks_status(False)
                + "\n   Alasan : " + alasan(s) + "\n" + rincian)


# ===================== LAPORAN SKENARIO =====================
# Tiga variasi input ditulis langsung sebagai argumen dan boleh diganti.

print(judul("1. PENDAFTARAN"))
print(laporan("ID baru",
              daftar(dua(), "tono"),
              rincian_db(data(daftar(dua(), "tono")))))
print(laporan("ID sudah dipakai",
              daftar(dua(), "sari"),
              rincian_db(data(daftar(dua(), "sari")))))
print(laporan("ID kosong",
              daftar(dua(), ""),
              rincian_db(data(daftar(dua(), "")))))

print(judul("2. PEMBAYARAN (harga Rp500000)"))
print(laporan("Nominal sesuai : 500000",
              ganti_paket(baru(), "bayar", 500000, "berhasil"),
              rincian_akun(data(ganti_paket(baru(), "bayar", 500000, "berhasil")))))
print(laporan("Nominal kurang : 400000",
              ganti_paket(baru(), "bayar", 400000, "berhasil"),
              rincian_akun(data(ganti_paket(baru(), "bayar", 400000, "berhasil")))))
print(laporan("Nominal lebih  : 600000",
              ganti_paket(baru(), "bayar", 600000, "berhasil"),
              rincian_akun(data(ganti_paket(baru(), "bayar", 600000, "berhasil")))))

print(judul("3. CHAT"))
print(laporan("Pesan halo",
              kirim_chat(baru(), "halo"),
              rincian_akun(data(kirim_chat(baru(), "halo")))))
print(laporan("Pesan kosong",
              kirim_chat(baru(), ""),
              rincian_akun(data(kirim_chat(baru(), "")))))
print(laporan("Pesan 201 karakter",
              kirim_chat(baru(), "a" * 201),
              rincian_akun(data(kirim_chat(baru(), "a" * 201)))))

print(judul("4. REDEEM KUPON AKTIVASI"))
print(laporan("Punya kupon",
              redeem_aktivasi(lama(3600)),
              rincian_akun(data(redeem_aktivasi(lama(3600))))))
print(laporan("Tidak punya kupon",
              redeem_aktivasi(baru()),
              rincian_akun(data(redeem_aktivasi(baru())))))
print(laporan("Paket bayar masih aktif",
              redeem_aktivasi(bayar()),
              rincian_akun(data(redeem_aktivasi(bayar())))))

print(judul("5. REDEEM KUPON RESET"))
print(laporan("Punya kupon, kuota terpakai",
              redeem_reset(data(proses_chat(lama(25), 100))),
              rincian_akun(data(redeem_reset(data(proses_chat(lama(25), 100)))))))
print(laporan("Kuota masih penuh",
              redeem_reset(lama(25)),
              rincian_akun(data(redeem_reset(lama(25))))))
print(laporan("Tidak punya kupon",
              redeem_reset(habis()),
              rincian_akun(data(redeem_reset(habis())))))

print(judul("6. PERPINDAHAN WAKTU (akun paket bayar)"))
print(laporan("Maju 719 jam",
              maju_waktu(bayar(), 719),
              rincian_akun(data(maju_waktu(bayar(), 719)))))
print(laporan("Maju 720 jam",
              maju_waktu(bayar(), 720),
              rincian_akun(data(maju_waktu(bayar(), 720)))))
print(laporan("Maju -1 jam",
              maju_waktu(bayar(), -1),
              rincian_akun(data(maju_waktu(bayar(), -1)))))