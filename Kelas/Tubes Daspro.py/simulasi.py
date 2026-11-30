# SIMULASI LAYANAN CHATGPT (paradigma fungsional)
#
# TIPE (semuanya tuple, tidak pernah diubah):
#   Akun    : (id, paket, kuota, periode, bulan, kupon, riwayat)
#   Periode : (jam 0..4, rangkaian_reset 0..4)
#   Bulan   : (jam 0..719, rangkaian_gratis 0..4)
#   Kupon   : (aktivasi 0..1, total_aktivasi 0..5, reset 0..5)
#   Struk   : (berhasil, alasan, data, keluaran)
#   Database: tuple of Akun
#
# ASUMSI:
#   1. Waktu berupa jam bulat. 1 bulan = 720 jam = 144 periode.
#   2. Periode berjalan otomatis walaupun tidak ada chat.
#   3. Hitungan bulan dimulai saat daftar dan diulang saat ganti paket.
#   4. Redeem reset tidak mengubah hitungan bulan.
#   5. Akhir periode diproses sebelum akhir bulan.
#   6. Satu kali maju waktu dibatasi 0..72000 jam (batas rekursi).

# DEFINISI TYPE
#   type Periode : <j: 0..4, r: 0..4>
#   type Bulan : <j: 0..719, r: 0..4>
#   type Kupon : <aktivasi: 0..1, total: 0..5, reset: 0..5>
#   type Akun : <id: string, paket: "gratis"|"bayar", kuota: integer>=0, periode: Periode, bulan: Bulan, kupon: Kupon, riwayat: tuple>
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
#   make_akun(id, paket, kuota, periode, bulan, kupon, riwayat) : membentuk Akun dari komponennya
# REALISASI
def make_akun(id, paket, kuota, periode, bulan, kupon, riwayat):
    return (id, paket, kuota, periode, bulan, kupon, riwayat)

# DEFINISI DAN SPESIFIKASI
#   make_struk : boolean, string, (Akun atau Database), string -> Struk
#   make_struk(berhasil, alasan, data, keluaran) : membentuk Struk hasil operasi
# REALISASI
def make_struk(berhasil, alasan, data, keluaran):
    return (berhasil, alasan, data, keluaran)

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
#   is_id_terpakai(db, id) : True jika id sudah ada di db (rekursif)
# REALISASI
def is_id_terpakai(db, id):
    if db == ():
        return False
    elif id_akun(db[0]) == id:
        return True
    else:
        return is_id_terpakai(db[1:], id)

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
#   tolak(sebab, lama) : struk penolakan tanpa perubahan data
# REALISASI
def tolak(sebab, lama):
    return make_struk(False, sebab, lama, "")

# DEFINISI DAN SPESIFIKASI
#   akun_baru : string -> Akun
#   akun_baru(id) : akun gratis dengan keadaan awal
# REALISASI
def akun_baru(id):
    return make_akun(id, "gratis", 1000, make_periode(0, 0),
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
#   lewati : Akun, integer -> Akun
#   lewati(a, t) : akun setelah t jam; prasyarat: t tidak melewati akhir bulan
# REALISASI
def lewati(a, t):
    total = jam_periode(periode(a)) + t
    selesai = total // 5
    b = make_bulan(jam_bulan(bulan(a)) + t, rangkaian_gratis(bulan(a)))
    if selesai == 0:
        return make_akun(
            id_akun(a), paket(a), kuota(a),
            make_periode(total, rangkaian_reset(periode(a))),
            b, kupon(a), riwayat(a))
    else:
        # periode pertama yang kuotanya habis memutus rangkaian
        awal = 0 if kuota(a) == 0 else rangkaian_reset(periode(a))
        hitung = selesai - 1 if kuota(a) == 0 else selesai
        k = kupon(a)
        reset = minimum(5, kupon_reset(k) + (awal + hitung) // 5)
        return make_akun(
            id_akun(a), paket(a), batas_kuota(paket(a)),
            make_periode(total % 5, (awal + hitung) % 5),
            b, make_kupon(kupon_aktivasi(k), total_aktivasi(k), reset),
            riwayat(a))

# DEFINISI DAN SPESIFIKASI
#   akhir_bulan_gratis : Akun -> Akun
#   akhir_bulan_gratis(a) : akun setelah satu bulan gratis selesai, termasuk bonus kupon aktivasi
# REALISASI
def akhir_bulan_gratis(a):
    k = kupon(a)
    rangkaian = rangkaian_gratis(bulan(a)) + 1
    dapat = (rangkaian == 5 and kupon_aktivasi(k) == 0
             and total_aktivasi(k) < 5)
    k_baru = (make_kupon(1, total_aktivasi(k) + 1, kupon_reset(k))
              if dapat else k)
    return make_akun(
        id_akun(a), "gratis", 1000, make_periode(0, 0),
        make_bulan(0, rangkaian % 5), k_baru, riwayat(a))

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
#   jalankan_waktu(a, t) : akun setelah t jam, diproses per batas bulan (rekursif)
# REALISASI
def jalankan_waktu(a, t):
    sisa = 720 - jam_bulan(bulan(a))
    if t < sisa:
        return lewati(a, t)
    else:
        return jalankan_waktu(akhir_bulan(lewati(a, sisa)), t - sisa)

# --- OPERASI ---
# Database : tuple of Akun, () adalah database kosong
# DEFINISI DAN SPESIFIKASI
#   daftar : Database, string -> Struk
#   daftar(db, id) : mendaftarkan id baru ke database
# REALISASI
def daftar(db, id):
    if id == "":
        return tolak("identitas kosong", db)
    elif is_id_terpakai(db, id):
        return tolak("identitas sudah digunakan", db)
    else:
        baru = akun_baru(id)
        return make_struk(True, "", db + (baru,), baru)

# DEFINISI DAN SPESIFIKASI
#   cari_akun : Database, string -> Akun
#   cari_akun(db, id) : akun beridentitas id; prasyarat: id terdaftar (rekursif)
# REALISASI
def cari_akun(db, id):
    if id_akun(db[0]) == id:
        return db[0]
    else:
        return cari_akun(db[1:], id)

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
#   kirim_chat : Akun, string -> Struk
#   kirim_chat(a, pesan) : memproses chat; biaya 5 per karakter, jawaban 4 kali panjang
# REALISASI
def kirim_chat(a, pesan):
    n = panjang(pesan)
    biaya = 5 * n
    if n == 0:
        return tolak("pesan kosong", a)
    elif biaya > kuota(a):
        return tolak("kuota tidak cukup", a)
    else:
        baru = make_akun(
            id_akun(a), paket(a), kuota(a) - biaya, periode(a),
            bulan(a), kupon(a), riwayat(a) + ((n, biaya),))
        return terima(baru, "#" * (4 * n))

# DEFINISI DAN SPESIFIKASI
#   redeem_aktivasi : Akun -> Struk
#   redeem_aktivasi(a) : memakai kupon aktivasi untuk satu bulan paket bayar
# REALISASI
def redeem_aktivasi(a):
    k = kupon(a)
    if not is_gratis(a):
        return tolak("paket berbayar masih aktif", a)
    elif kupon_aktivasi(k) == 0:
        return tolak("tidak punya kupon aktivasi", a)
    else:
        sisa = make_kupon(0, total_aktivasi(k), kupon_reset(k))
        return terima(mulai_paket(a, "bayar", sisa), "")

# DEFINISI DAN SPESIFIKASI
#   redeem_reset : Akun -> Struk
#   redeem_reset(a) : memakai kupon reset untuk memulihkan kuota
# REALISASI
def redeem_reset(a):
    k = kupon(a)
    if kupon_reset(k) == 0:
        return tolak("tidak punya kupon reset", a)
    elif kuota(a) == batas_kuota(paket(a)):
        return tolak("kuota masih penuh", a)
    else:
        sisa = make_kupon(kupon_aktivasi(k), total_aktivasi(k),
                          kupon_reset(k) - 1)
        baru = make_akun(
            id_akun(a), paket(a), batas_kuota(paket(a)),
            make_periode(0, 0), bulan(a), sisa, riwayat(a))
        return terima(baru, "")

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
# Setiap baris harus mencetak True.

A = akun_baru("sari")
B = data(ganti_paket(A, "bayar", 500000, "berhasil"))
H = data(kirim_chat(A, "a" * 200))          # kuota habis
K = data(maju_waktu(A, 3600))               # punya dua jenis kupon
DB = data(daftar((), "sari"))
DB2 = data(daftar(DB, "budi"))

# konstruktor
print(make_periode(0, 0) == (0, 0))
print(make_periode(4, 4) == (4, 4))
print(make_periode(2, 1) == (2, 1))
print(make_bulan(0, 0) == (0, 0))
print(make_bulan(719, 4) == (719, 4))
print(make_bulan(10, 2) == (10, 2))
print(make_kupon(0, 0, 0) == (0, 0, 0))
print(make_kupon(1, 5, 5) == (1, 5, 5))
print(make_kupon(0, 2, 3) == (0, 2, 3))
print(make_akun("a", "gratis", 1000, (0, 0), (0, 0), (0, 0, 0), ())[0] == "a")
print(make_akun("b", "bayar", 100000, (0, 0), (0, 0), (0, 0, 0), ())[2] == 100000)
print(make_akun("c", "gratis", 0, (4, 4), (719, 4), (1, 5, 5), ())[2] == 0)
print(make_struk(True, "", A, "") == (True, "", A, ""))
print(make_struk(False, "x", A, "") == (False, "x", A, ""))
print(make_struk(True, "", (), "##") == (True, "", (), "##"))

# selektor tipe waktu dan kupon
print(jam_periode((0, 1)) == 0)
print(jam_periode((4, 0)) == 4)
print(jam_periode((2, 3)) == 2)
print(rangkaian_reset((1, 0)) == 0)
print(rangkaian_reset((0, 4)) == 4)
print(rangkaian_reset((3, 2)) == 2)
print(jam_bulan((0, 1)) == 0)
print(jam_bulan((719, 0)) == 719)
print(jam_bulan((24, 3)) == 24)
print(rangkaian_gratis((1, 0)) == 0)
print(rangkaian_gratis((0, 4)) == 4)
print(rangkaian_gratis((5, 2)) == 2)
print(kupon_aktivasi((0, 0, 0)) == 0)
print(kupon_aktivasi((1, 1, 0)) == 1)
print(kupon_aktivasi((0, 5, 5)) == 0)
print(total_aktivasi((0, 0, 0)) == 0)
print(total_aktivasi((0, 5, 0)) == 5)
print(total_aktivasi((1, 3, 2)) == 3)
print(kupon_reset((0, 0, 0)) == 0)
print(kupon_reset((0, 0, 5)) == 5)
print(kupon_reset((1, 1, 2)) == 2)

# selektor akun
print(id_akun(A) == "sari")
print(id_akun(B) == "sari")
print(id_akun(akun_baru("x")) == "x")
print(paket(A) == "gratis")
print(paket(B) == "bayar")
print(paket(K) == "gratis")
print(kuota(A) == 1000)
print(kuota(B) == 100000)
print(kuota(H) == 0)
print(periode(A) == (0, 0))
print(periode(H) == (0, 0))
print(periode(data(maju_waktu(A, 7))) == (2, 1))
print(bulan(A) == (0, 0))
print(bulan(K) == (0, 0))
print(bulan(data(maju_waktu(A, 721))) == (1, 1))
print(kupon(A) == (0, 0, 0))
print(kupon(K) == (1, 1, 5))
print(kupon(data(maju_waktu(A, 25))) == (0, 0, 1))
print(riwayat(A) == ())
print(riwayat(H) == ((200, 1000),))
print(riwayat(data(kirim_chat(H, "a"))) == ((200, 1000),))

# selektor struk
print(berhasil(daftar((), "a")) == True)
print(berhasil(daftar(DB, "sari")) == False)
print(berhasil(kirim_chat(A, "")) == False)
print(alasan(daftar((), "a")) == "")
print(alasan(daftar(DB, "sari")) == "identitas sudah digunakan")
print(alasan(kirim_chat(A, "")) == "pesan kosong")
print(data(daftar(DB, "sari")) == DB)
print(data(kirim_chat(A, "")) == A)
print(data(maju_waktu(A, 0)) == A)
print(keluaran(kirim_chat(A, "a")) == "####")
print(keluaran(kirim_chat(A, "")) == "")
print(keluaran(redeem_reset(A)) == "")

# predikat
print(is_gratis(A) == True)
print(is_gratis(B) == False)
print(is_gratis(K) == True)
print(is_id_terpakai((), "sari") == False)
print(is_id_terpakai(DB2, "budi") == True)
print(is_id_terpakai(DB2, "Budi") == False)
print(is_bayar_sah(500000, "berhasil") == True)
print(is_bayar_sah(499999, "berhasil") == False)
print(is_bayar_sah(500000, "gagal") == False)

# fungsi antara
print(batas_kuota("gratis") == 1000)
print(batas_kuota("bayar") == 100000)
print(batas_kuota(paket(K)) == 1000)
print(minimum(1, 5) == 1)
print(minimum(7, 5) == 5)
print(minimum(5, 5) == 5)
print(panjang("") == 0)
print(panjang("a b!") == 4)
print(panjang("a" * 20000) == 20000)
print(terima(A, "") == (True, "", A, ""))
print(terima(B, "") == (True, "", B, ""))
print(terima(A, "####") == (True, "", A, "####"))
print(tolak("x", A) == (False, "x", A, ""))
print(tolak("y", ()) == (False, "y", (), ""))
print(tolak("z", B) == (False, "z", B, ""))
print(akun_baru("a") == ("a", "gratis", 1000, (0, 0), (0, 0), (0, 0, 0), ()))
print(id_akun(akun_baru("budi")) == "budi")
print(riwayat(akun_baru("c")) == ())
print(kuota(mulai_paket(A, "bayar", (0, 0, 0))) == 100000)
print(kuota(mulai_paket(B, "gratis", (0, 0, 0))) == 1000)
print(bulan(mulai_paket(data(maju_waktu(A, 1440)), "bayar", (0, 0, 0))) == (0, 0))
print(periode(lewati(A, 0)) == (0, 0))
print(periode(lewati(A, 5)) == (0, 1))
print(kupon(lewati(H, 25)) == (0, 0, 0))     # periode habis memutus
print(bulan(akhir_bulan_gratis(A)) == (0, 1))
print(kupon(akhir_bulan_gratis(data(maju_waktu(A, 2880)))) == (1, 1, 5))
print(kupon(akhir_bulan_gratis(data(maju_waktu(K, 2880)))) == (1, 1, 5))
print(bulan(akhir_bulan(A)) == (0, 1))
print(paket(akhir_bulan(B)) == "gratis")
print(bulan(akhir_bulan(B)) == (0, 0))
print(jalankan_waktu(A, 0) == A)
print(bulan(jalankan_waktu(A, 719)) == (719, 0))
print(bulan(jalankan_waktu(A, 720)) == (0, 1))

# pendaftaran dan database
print(berhasil(daftar((), "sari")) == True)
print(daftar(DB, "sari") == (False, "identitas sudah digunakan", DB, ""))
print(alasan(daftar(DB, "")) == "identitas kosong")
print(cari_akun(DB, "sari") == A)
print(id_akun(cari_akun(DB2, "budi")) == "budi")
print(cari_akun(DB2, "sari") == A)
print(simpan_akun(DB, B) == (B,))
print(simpan_akun((), A) == ())
print(cari_akun(simpan_akun(DB2, H), "sari") == H)

# pergantian paket dan pembayaran
print(paket(B) == "bayar" and kuota(B) == 100000)
print(ganti_paket(A, "bayar", 400000, "berhasil") == tolak("pembayaran tidak sah", A))
print(ganti_paket(A, "bayar", 500000, "gagal") == tolak("pembayaran tidak sah", A))
print(alasan(ganti_paket(B, "bayar", 500000, "berhasil")) == "paket sedang aktif")
print(paket(data(ganti_paket(B, "gratis", 0, ""))) == "gratis")
print(alasan(ganti_paket(A, "emas", 0, "")) == "paket tidak dikenal")

# chat
print(kuota(data(kirim_chat(A, "halo!"))) == 975)
print(kuota(H) == 0)                          # tepat sisa kuota
print(alasan(kirim_chat(A, "a" * 201)) == "kuota tidak cukup")
print(alasan(kirim_chat(H, "a")) == "kuota tidak cukup")

# redeem kupon aktivasi
R = data(redeem_aktivasi(K))
print(paket(R) == "bayar" and kupon(R) == (0, 1, 5))
print(alasan(redeem_aktivasi(A)) == "tidak punya kupon aktivasi")
print(alasan(redeem_aktivasi(B)) == "paket berbayar masih aktif")

# redeem kupon reset
P = data(kirim_chat(K, "a"))
print(kuota(data(redeem_reset(P))) == 1000 and kupon(data(redeem_reset(P))) == (1, 1, 4))
print(alasan(redeem_reset(K)) == "kuota masih penuh")
print(alasan(redeem_reset(H)) == "tidak punya kupon reset")

# simulasi waktu
print(kupon(data(maju_waktu(A, 24))) == (0, 0, 0))
print(kupon(data(maju_waktu(A, 25))) == (0, 0, 1))
print(kupon(data(maju_waktu(A, 3599))) == (0, 0, 5))
print(kupon(data(maju_waktu(A, 3600))) == (1, 1, 5))
print(total_aktivasi(kupon(data(maju_waktu(K, 3600)))) == 1)   # kupon masih ada
print(paket(data(maju_waktu(B, 719))) == "bayar")
print(paket(data(maju_waktu(B, 720))) == "gratis")
print(kuota(data(maju_waktu(H, 4))) == 0)
print(kuota(data(maju_waktu(H, 5))) == 1000)
print(alasan(maju_waktu(A, -1)) == "jam di luar 0..72000")
print(berhasil(maju_waktu(A, 72000)) == True)
print(berhasil(maju_waktu(A, 72001)) == False)

# batas lima pemberian kupon aktivasi
def pakai_berulang(a, n):
    if n == 0:
        return a
    else:
        b = data(redeem_aktivasi(data(maju_waktu(a, 3600))))
        c = data(ganti_paket(b, "gratis", 0, ""))
        return pakai_berulang(c, n - 1)

print(total_aktivasi(kupon(pakai_berulang(A, 1))) == 1)
print(total_aktivasi(kupon(pakai_berulang(A, 5))) == 5)
print(kupon(data(maju_waktu(pakai_berulang(A, 5), 3600))) == (0, 5, 5))