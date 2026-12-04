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
#   type Periode : <j: integer 0..4, r: integer 0..4>
#   type Bulan : <j: integer 0..719, r: integer 0..4>
#   type Kupon : <aktivasi: 0..1, total: 0..5, reset: 0..5>
#   type Chat : <n: integer>0, biaya: integer>0>
#   type Riwayat : tuple of Chat
#   type Akun : <id: string, paket: "gratis"|"bayar", kuota: integer>=0,
#                periode: Periode, bulan: Bulan, kupon: Kupon, riwayat: Riwayat>
#   type Database : tuple of Akun, () adalah database kosong
#   type Struk : <berhasil: boolean, alasan: string, data: Akun|Database, keluaran: string>

# ============ BAGIAN 1: KONSTRUKTOR ============

# DEFINISI DAN SPESIFIKASI
#   make_periode : 2 integer -> Periode
#   make_periode(jam, rangkaian) : membentuk Periode dari jam berjalan dan rangkaian reset
# REALISASI
def make_periode(jam, rangkaian):
    return (jam, rangkaian)

# DEFINISI DAN SPESIFIKASI
#   make_bulan : 2 integer -> Bulan
#   make_bulan(jam, rangkaian) : membentuk Bulan dari jam berjalan dan rangkaian gratis
# REALISASI
def make_bulan(jam, rangkaian):
    return (jam, rangkaian)

# DEFINISI DAN SPESIFIKASI
#   make_kupon : 3 integer -> Kupon
#   make_kupon(aktivasi, total, reset) : membentuk Kupon dari aktivasi, total aktivasi, dan reset
# REALISASI
def make_kupon(aktivasi, total, reset):
    return (aktivasi, total, reset)

# DEFINISI DAN SPESIFIKASI
#   make_akun : <id, paket, kuota, periode, bulan, kupon, riwayat> -> Akun
#   make_akun(ident, pkt, sisa, per, bln, kpn, rwy) : membentuk Akun dari komponennya
# REALISASI
def make_akun(ident, pkt, sisa, per, bln, kpn, rwy):
    return (ident, pkt, sisa, per, bln, kpn, rwy)

# DEFINISI DAN SPESIFIKASI
#   make_struk : boolean, string, (Akun atau Database), string -> Struk
#   make_struk(ok, sebab, isi, jawab) : membentuk Struk hasil operasi
# REALISASI
def make_struk(ok, sebab, isi, jawab):
    return (ok, sebab, isi, jawab)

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
#   riwayat : Akun -> tuple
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
    if db == ():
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
                     make_bulan(0, 0), make_kupon(0, 0, 0), ())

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
        return make_struk(True, "", db + (akun_baru(ident),), akun_baru(ident))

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
    if db == ():
        return ()
    elif id_akun(db[0]) == id_akun(a):
        return (a,) + db[1:]
    else:
        return (db[0],) + simpan_akun(db[1:], a)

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
                bulan(a), kupon(a), riwayat(a) + ((n, 5 * n),)),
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
# Bagian interaktif (paling bawah): pengguna mengetik input sendiri.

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
    return data(daftar(data(daftar((), "sari")), "budi"))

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

print(baru() == ("sari", "gratis", 1000, (0, 0), (0, 0), (0, 0, 0), ()))
print(bayar() == ("sari", "bayar", 100000, (0, 0), (0, 0), (0, 0, 0), ()))
print(habis() == ("sari", "gratis", 0, (0, 0), (0, 0), (0, 0, 0), ((200, 1000),)))
print(lama(0) == baru())
print(lama(27) == ("sari", "gratis", 1000, (2, 0), (27, 0), (0, 0, 1), ()))
print(lama(3600) == ("sari", "gratis", 1000, (0, 0), (0, 0), (1, 1, 5), ()))
print(dua() == (akun_baru("sari"), akun_baru("budi")))
print(pakai_berulang(baru(), 0) == baru())
print(total_aktivasi(kupon(pakai_berulang(baru(), 1))) == 1)
print(total_aktivasi(kupon(pakai_berulang(baru(), 5))) == 5)

# ---------- KONSTRUKTOR ----------
# make_periode
print(make_periode(0, 0) == (0, 0))
print(make_periode(2, 3) == (2, 3))
print(make_periode(4, 4) == (4, 4))
# make_bulan
print(make_bulan(0, 0) == (0, 0))
print(make_bulan(360, 2) == (360, 2))
print(make_bulan(719, 4) == (719, 4))
# make_kupon
print(make_kupon(0, 0, 0) == (0, 0, 0))
print(make_kupon(1, 3, 2) == (1, 3, 2))
print(make_kupon(1, 5, 5) == (1, 5, 5))
# make_akun
print(make_akun("sari", "gratis", 1000, (0, 0), (0, 0), (0, 0, 0), ()) == baru())
print(make_akun("budi", "bayar", 100000, (1, 2), (3, 0), (0, 1, 2), ()) == ("budi", "bayar", 100000, (1, 2), (3, 0), (0, 1, 2), ()))
print(make_akun("a", "gratis", 0, (4, 4), (719, 4), (1, 5, 5), ((200, 1000),)) == ("a", "gratis", 0, (4, 4), (719, 4), (1, 5, 5), ((200, 1000),)))
# make_struk
print(make_struk(True, "", baru(), "") == (True, "", baru(), ""))
print(make_struk(False, "pesan kosong", baru(), "") == (False, "pesan kosong", baru(), ""))
print(make_struk(True, "", (), "####") == (True, "", (), "####"))

# ---------- SELEKTOR ----------
# jam_periode
print(jam_periode((0, 0)) == 0)
print(jam_periode((2, 3)) == 2)
print(jam_periode((4, 1)) == 4)
# rangkaian_reset
print(rangkaian_reset((0, 0)) == 0)
print(rangkaian_reset((2, 3)) == 3)
print(rangkaian_reset((1, 4)) == 4)
# jam_bulan
print(jam_bulan((0, 0)) == 0)
print(jam_bulan((360, 2)) == 360)
print(jam_bulan((719, 4)) == 719)
# rangkaian_gratis
print(rangkaian_gratis((0, 0)) == 0)
print(rangkaian_gratis((360, 2)) == 2)
print(rangkaian_gratis((719, 4)) == 4)
# kupon_aktivasi
print(kupon_aktivasi((0, 0, 0)) == 0)
print(kupon_aktivasi((1, 3, 2)) == 1)
print(kupon_aktivasi((0, 5, 5)) == 0)
# total_aktivasi
print(total_aktivasi((0, 0, 0)) == 0)
print(total_aktivasi((1, 3, 2)) == 3)
print(total_aktivasi((0, 5, 5)) == 5)
# kupon_reset
print(kupon_reset((0, 0, 0)) == 0)
print(kupon_reset((1, 3, 2)) == 2)
print(kupon_reset((0, 5, 5)) == 5)
# id_akun
print(id_akun(baru()) == "sari")
print(id_akun(akun_baru("budi")) == "budi")
print(id_akun(akun_baru("user 01")) == "user 01")
# paket
print(paket(baru()) == "gratis")
print(paket(bayar()) == "bayar")
print(paket(lama(3600)) == "gratis")
# kuota
print(kuota(baru()) == 1000)
print(kuota(bayar()) == 100000)
print(kuota(habis()) == 0)
# periode
print(periode(baru()) == (0, 0))
print(periode(lama(4)) == (4, 0))
print(periode(lama(22)) == (2, 4))
# bulan
print(bulan(baru()) == (0, 0))
print(bulan(lama(719)) == (719, 0))
print(bulan(lama(2881)) == (1, 4))
# kupon
print(kupon(baru()) == (0, 0, 0))
print(kupon(lama(25)) == (0, 0, 1))
print(kupon(lama(3600)) == (1, 1, 5))
# riwayat
print(riwayat(baru()) == ())
print(riwayat(habis()) == ((200, 1000),))
print(riwayat(data(proses_chat(data(proses_chat(baru(), 2)), 3))) == ((2, 10), (3, 15)))
# berhasil
print(berhasil(daftar((), "sari")) == True)
print(berhasil(daftar(dua(), "sari")) == False)
print(berhasil(proses_chat(baru(), 0)) == False)
# alasan
print(alasan(daftar((), "sari")) == "")
print(alasan(daftar((), "")) == "identitas kosong")
print(alasan(proses_chat(baru(), 201)) == "kuota tidak cukup")
# data
print(data(daftar((), "sari")) == (baru(),))
print(data(proses_chat(baru(), 201)) == baru())
print(data(ganti_paket(baru(), "gratis", 0, "")) == baru())
# keluaran
print(keluaran(proses_chat(baru(), 1)) == "####")
print(keluaran(proses_chat(baru(), 2)) == "########")
print(keluaran(proses_chat(baru(), 0)) == "")

# ---------- PREDIKAT ----------
# is_gratis
print(is_gratis(baru()) == True)
print(is_gratis(bayar()) == False)
print(is_gratis(data(maju_waktu(bayar(), 720))) == True)
# is_id_terpakai
print(is_id_terpakai((), "sari") == False)
print(is_id_terpakai(dua(), "sari") == True)
print(is_id_terpakai(dua(), "budi") == True)
print(is_id_terpakai(dua(), "tono") == False)
# is_bayar_sah
print(is_bayar_sah(500000, "berhasil") == True)
print(is_bayar_sah(499999, "berhasil") == False)
print(is_bayar_sah(500001, "berhasil") == False)
print(is_bayar_sah(500000, "gagal") == False)
# is_dapat_aktivasi
print(is_dapat_aktivasi(baru()) == False)
print(is_dapat_aktivasi(lama(2880)) == True)
print(is_dapat_aktivasi(lama(6480)) == False)                    # kupon masih tersimpan

# ---------- FUNGSI ANTARA ----------
# batas_kuota (seluruh kemungkinan: dua paket)
print(batas_kuota("gratis") == 1000)
print(batas_kuota("bayar") == 100000)
# minimum
print(minimum(3, 5) == 3)
print(minimum(7, 5) == 5)
print(minimum(5, 5) == 5)
# panjang
print(panjang("") == 0)
print(panjang("a") == 1)
print(panjang("halo, dunia!") == 12)
print(panjang("a" * 20001) == 20001)
# terima
print(terima(baru(), "") == (True, "", baru(), ""))
print(terima(bayar(), "####") == (True, "", bayar(), "####"))
print(terima(habis(), "ok") == (True, "", habis(), "ok"))
# tolak
print(tolak("pesan kosong", baru()) == (False, "pesan kosong", baru(), ""))
print(tolak("kuota tidak cukup", habis()) == (False, "kuota tidak cukup", habis(), ""))
print(tolak("identitas kosong", ()) == (False, "identitas kosong", (), ""))
# akun_baru
print(akun_baru("sari") == ("sari", "gratis", 1000, (0, 0), (0, 0), (0, 0, 0), ()))
print(akun_baru("b") == ("b", "gratis", 1000, (0, 0), (0, 0), (0, 0, 0), ()))
print(akun_baru("user 01") == ("user 01", "gratis", 1000, (0, 0), (0, 0), (0, 0, 0), ()))
# mulai_paket
print(mulai_paket(baru(), "bayar", (0, 0, 0)) == bayar())
print(mulai_paket(lama(1447), "gratis", (0, 0, 5)) == ("sari", "gratis", 1000, (0, 0), (0, 2), (0, 0, 5), ()))
print(mulai_paket(habis(), "bayar", (0, 0, 0)) == ("sari", "bayar", 100000, (0, 0), (0, 0), (0, 0, 0), ((200, 1000),)))
# hitung_rangkaian
print(hitung_rangkaian(baru(), 1) == 1)
print(hitung_rangkaian(habis(), 1) == 0)
print(hitung_rangkaian(habis(), 6) == 5)
print(hitung_rangkaian(lama(5), 2) == 3)
# lewati
print(lewati(baru(), 0) == baru())
print(periode(lewati(baru(), 4)) == (4, 0))
print(periode(lewati(baru(), 5)) == (0, 1))
print(kuota(lewati(habis(), 5)) == 1000 and periode(lewati(habis(), 5)) == (0, 0))
print(bulan(lewati(baru(), 720)) == (0, 0) and periode(lewati(baru(), 720)) == (0, 4))
# akhir_bulan_gratis
print(bulan(akhir_bulan_gratis(baru())) == (0, 1))
print(bulan(akhir_bulan_gratis(lama(2880))) == (0, 0) and kupon(akhir_bulan_gratis(lama(2880))) == (1, 1, 5))
print(kupon(akhir_bulan_gratis(lama(6480))) == (1, 1, 5))        # tidak bertambah
# akhir_bulan
print(bulan(akhir_bulan(baru())) == (0, 1))
print(akhir_bulan(bayar()) == baru())
print(kupon(akhir_bulan(lama(2880))) == (1, 1, 5))
# jalankan_waktu
print(jalankan_waktu(baru(), 0) == baru())
print(bulan(jalankan_waktu(baru(), 719)) == (719, 0))
print(bulan(jalankan_waktu(baru(), 720)) == (0, 1))
print(bulan(jalankan_waktu(baru(), 1445)) == (5, 2))
print(paket(jalankan_waktu(bayar(), 1440)) == "gratis" and bulan(jalankan_waktu(bayar(), 1440)) == (0, 1))

# ---------- OPERASI ----------
# daftar
print(daftar((), "sari") == (True, "", (baru(),), baru()))
print(data(daftar(data(daftar((), "sari")), "budi")) == dua())
print(daftar(dua(), "sari") == (False, "identitas sudah digunakan", dua(), ""))
print(daftar(dua(), "") == (False, "identitas kosong", dua(), ""))
# cari_akun (prasyarat: identitas terdaftar)
print(cari_akun((baru(),), "sari") == baru())
print(cari_akun(dua(), "sari") == baru())
print(cari_akun(dua(), "budi") == akun_baru("budi"))
# simpan_akun
print(simpan_akun((), baru()) == ())
print(simpan_akun(dua(), bayar()) == (bayar(), akun_baru("budi")))
print(simpan_akun(dua(), data(proses_chat(akun_baru("budi"), 1))) == (baru(), data(proses_chat(akun_baru("budi"), 1))))
print(simpan_akun(dua(), akun_baru("tono")) == dua())             # id tidak ada
# ganti_paket
print(ganti_paket(baru(), "bayar", 500000, "berhasil") == terima(bayar(), ""))
print(ganti_paket(bayar(), "gratis", 0, "") == terima(baru(), ""))
print(ganti_paket(baru(), "bayar", 400000, "berhasil") == tolak("pembayaran tidak sah", baru()))
print(ganti_paket(baru(), "bayar", 500000, "gagal") == tolak("pembayaran tidak sah", baru()))
print(ganti_paket(bayar(), "bayar", 500000, "berhasil") == tolak("paket sedang aktif", bayar()))
print(ganti_paket(baru(), "gratis", 0, "") == tolak("paket sedang aktif", baru()))
print(ganti_paket(baru(), "emas", 0, "") == tolak("paket tidak dikenal", baru()))
# proses_chat
print(kuota(data(proses_chat(baru(), 1))) == 995)
print(kuota(data(proses_chat(baru(), 200))) == 0)                 # tepat sisa kuota
print(proses_chat(baru(), 0) == tolak("pesan kosong", baru()))
print(proses_chat(baru(), 201) == tolak("kuota tidak cukup", baru()))
print(proses_chat(habis(), 1) == tolak("kuota tidak cukup", habis()))
# kirim_chat
print(kuota(data(kirim_chat(baru(), "halo!"))) == 975)
print(keluaran(kirim_chat(baru(), " ?")) == "########")           # spasi dan tanda baca
print(kirim_chat(baru(), "") == tolak("pesan kosong", baru()))
print(kirim_chat(baru(), "a" * 201) == tolak("kuota tidak cukup", baru()))
# redeem_aktivasi
print(paket(data(redeem_aktivasi(lama(3600)))) == "bayar" and kupon(data(redeem_aktivasi(lama(3600)))) == (0, 1, 5))
print(redeem_aktivasi(baru()) == tolak("tidak punya kupon aktivasi", baru()))
print(redeem_aktivasi(bayar()) == tolak("paket berbayar masih aktif", bayar()))
# redeem_reset
print(kuota(data(redeem_reset(data(proses_chat(lama(3600), 1))))) == 1000 and kupon(data(redeem_reset(data(proses_chat(lama(3600), 1))))) == (1, 1, 4))
print(kuota(data(redeem_reset(data(proses_chat(data(ganti_paket(lama(25), "bayar", 500000, "berhasil")), 1))))) == 100000)
print(redeem_reset(lama(25)) == tolak("kuota masih penuh", lama(25)))
print(redeem_reset(habis()) == tolak("tidak punya kupon reset", habis()))
# maju_waktu
print(maju_waktu(baru(), 0) == terima(baru(), ""))
print(berhasil(maju_waktu(baru(), 72000)) == True)
print(maju_waktu(baru(), -1) == tolak("jam di luar 0..72000", baru()))
print(maju_waktu(baru(), 72001) == tolak("jam di luar 0..72000", baru()))

# ---------- SKENARIO PEROLEHAN KUPON ----------
print(kupon(lama(24)) == (0, 0, 0))
print(kupon(lama(3599)) == (0, 0, 5))
print(total_aktivasi(kupon(data(maju_waktu(lama(3600), 3600)))) == 1)     # kupon masih ada
print(kupon(data(maju_waktu(pakai_berulang(baru(), 5), 3600))) == (0, 5, 5))  # batas lima pemberian
print(bulan(data(ganti_paket(data(ganti_paket(lama(2880), "bayar", 500000, "berhasil")), "gratis", 0, ""))) == (0, 0))  # paket bayar memutus rangkaian
print(kuota(data(maju_waktu(habis(), 4))) == 0)
print(kuota(data(maju_waktu(habis(), 5))) == 1000)
print(paket(data(maju_waktu(bayar(), 719))) == "bayar")
print(paket(data(maju_waktu(bayar(), 720))) == "gratis")

# ---------- UJI ASUMSI ----------
# A1: bulan genap tepat pada jam ke-720
print(bulan(lama(719)) == (719, 0) and bulan(lama(720)) == (0, 1))
# A2: tanpa chat pun periode berjalan
print(riwayat(lama(25)) == () and kupon_reset(kupon(lama(25))) == 1)
# A3: masa paket bayar dihitung sejak aktivasi, bukan sejak daftar
print(paket(data(maju_waktu(data(ganti_paket(lama(100), "bayar", 500000, "berhasil")), 719))) == "bayar")
# A4: redeem reset tidak mengubah hitungan bulan
print(bulan(data(redeem_reset(data(proses_chat(lama(27), 1))))) == (27, 0))
# A5: periode kelima yang selesai tepat di akhir bulan tetap memberi kupon
print(kupon(jalankan_waktu(make_akun("a", "gratis", 1000, (0, 4), (715, 0), (0, 0, 0), ()), 5)) == (0, 0, 1))
# A6: batas maju waktu
print(berhasil(maju_waktu(baru(), 72000)) == True and berhasil(maju_waktu(baru(), 72001)) == False)
# A7: identitas kosong
print(daftar((), "") == tolak("identitas kosong", ()))
# A8: chat ditolak tidak tercatat, riwayat bertahan saat ganti paket
print(riwayat(data(proses_chat(habis(), 1))) == ((200, 1000),))
print(riwayat(data(ganti_paket(habis(), "bayar", 500000, "berhasil"))) == ((200, 1000),))
# A9: paket tidak dikenal
print(alasan(ganti_paket(bayar(), "emas", 500000, "berhasil")) == "paket tidak dikenal")
# A10: pindah ke gratis tanpa pemeriksaan pembayaran
print(berhasil(ganti_paket(bayar(), "gratis", 123, "gagal")) == True)

# ===================== APLIKASI INTERAKTIF =====================

# DEFINISI DAN SPESIFIKASI
#   uji_bayar : Akun, integer -> string
#   uji_bayar(a, nominal) : keterangan hasil aktivasi paket bayar dengan nominal tersebut
#                           dan status pembayaran "berhasil"
# REALISASI
def uji_bayar(a, nominal):
    if berhasil(ganti_paket(a, "bayar", nominal, "berhasil")):
        return "SESUAI -> diterima, paket bayar aktif"
    elif nominal < 500000:
        return "KURANG -> ditolak: " + alasan(ganti_paket(a, "bayar", nominal, "berhasil"))
    elif nominal > 500000:
        return "LEBIH -> ditolak: " + alasan(ganti_paket(a, "bayar", nominal, "berhasil"))
    else:
        return "SESUAI -> ditolak: " + alasan(ganti_paket(a, "bayar", nominal, "berhasil"))

# DEFINISI DAN SPESIFIKASI
#   uji_chat : Struk -> string
#   uji_chat(s) : keterangan hasil pengiriman chat
# REALISASI
def uji_chat(s):
    if berhasil(s):
        return "DITERIMA -> jawaban: " + keluaran(s)
    else:
        return "DITOLAK -> " + alasan(s)

# DEFINISI DAN SPESIFIKASI
#   uji_waktu : Struk -> string
#   uji_waktu(s) : keterangan hasil memajukan waktu beserta paket akun
# REALISASI
def uji_waktu(s):
    if berhasil(s):
        return "DITERIMA -> paket sekarang: " + paket(data(s))
    else:
        return "DITOLAK -> " + alasan(s)

# uji otomatis fungsi interaktif
print(uji_bayar(baru(), 500000) == "SESUAI -> diterima, paket bayar aktif")
print(uji_bayar(baru(), 400000) == "KURANG -> ditolak: pembayaran tidak sah")
print(uji_bayar(baru(), 600000) == "LEBIH -> ditolak: pembayaran tidak sah")
print(uji_bayar(bayar(), 500000) == "SESUAI -> ditolak: paket sedang aktif")
print(uji_chat(kirim_chat(baru(), "a")) == "DITERIMA -> jawaban: ####")
print(uji_chat(kirim_chat(baru(), "")) == "DITOLAK -> pesan kosong")
print(uji_chat(kirim_chat(habis(), "a")) == "DITOLAK -> kuota tidak cukup")
print(uji_waktu(maju_waktu(bayar(), 719)) == "DITERIMA -> paket sekarang: bayar")
print(uji_waktu(maju_waktu(bayar(), 720)) == "DITERIMA -> paket sekarang: gratis")
print(uji_waktu(maju_waktu(bayar(), -1)) == "DITOLAK -> jam di luar 0..72000")

# Prasyarat: nominal dan jam diketik sebagai bilangan bulat tanpa titik.
print("")
print("=== UJI PEMBAYARAN (harga Rp500000) ===")
print(uji_bayar(baru(), int(input("Percobaan 1, masukkan nominal: "))))
print(uji_bayar(baru(), int(input("Percobaan 2, masukkan nominal: "))))
print(uji_bayar(baru(), int(input("Percobaan 3, masukkan nominal: "))))

print("")
print("=== UJI CHAT (akun gratis, kuota 1000) ===")
print(uji_chat(kirim_chat(baru(), input("Percobaan 1, ketik pesan: "))))
print(uji_chat(kirim_chat(baru(), input("Percobaan 2, ketik pesan: "))))
print(uji_chat(kirim_chat(baru(), input("Percobaan 3, ketik pesan: "))))

print("")
print("=== UJI WAKTU (akun paket bayar, masa aktif 720 jam) ===")
print(uji_waktu(maju_waktu(bayar(), int(input("Percobaan 1, masukkan jam: ")))))
print(uji_waktu(maju_waktu(bayar(), int(input("Percobaan 2, masukkan jam: ")))))
print(uji_waktu(maju_waktu(bayar(), int(input("Percobaan 3, masukkan jam: ")))))