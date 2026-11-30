# Nama file     : BinaryTree_24060126140191.py
# Nama pembuat  : Muhammad Deren julian
# NIM           : 24060126140191
# Tanggal       : 30 November 2026


from list_nim import *


# ------------------------------------------------------------------------------
# DEFINISI DAN SPESIFIKASI KONSTRUKTOR
# ------------------------------------------------------------------------------

def MakePB(A, L, R):
    """
    MakePB: elemen, PohonBiner, PohonBiner -> PohonBiner
    MakePB(A, L, R) membuat pohon biner dengan A sebagai akar, L sebagai sub
    pohon kiri, dan R sebagai sub pohon kanan. L dan R bisa berupa pohon
    kosong (), daun, maupun pohon biner utuh.
    Basis/Rekurens: -

    Contoh:
    MakePB(1, (), ()) -> (1, (), ())
    """
    # Realisasi
    return (A, L, R)


# ------------------------------------------------------------------------------
# DEFINISI DAN SPESIFIKASI SELEKTOR
# ------------------------------------------------------------------------------

def Akar(P):
    """
    Akar: PohonBiner tidak kosong -> elemen
    Akar(P) mengembalikan akar dari P. Jika P adalah (A, L, R), maka
    Akar(P) adalah A.
    Basis/Rekurens: -

    Contoh:
    Akar(P) -> 8
    """
    # Realisasi
    return P[0]


def Left(P):
    """
    Left: PohonBiner tidak kosong -> PohonBiner
    Left(P) mengembalikan sub pohon kiri dari P. Jika P adalah (A, L, R),
    maka Left(P) adalah L.
    Basis/Rekurens: -

    Contoh:
    Left(PL) -> (4, (3, (), ()), ())
    """
    # Realisasi
    return P[1]


def Right(P):
    """
    Right: PohonBiner tidak kosong -> PohonBiner
    Right(P) mengembalikan sub pohon kanan dari P. Jika P adalah (A, L, R),
    maka Right(P) adalah R.
    Basis/Rekurens: -

    Contoh:
    Right(PR) -> (4, (), (5, (), ()))
    """
    # Realisasi
    return P[2]


# ------------------------------------------------------------------------------
# DEFINISI DAN SPESIFIKASI PREDIKAT
# ------------------------------------------------------------------------------

def isTreePBEmpty(P):
    """
    isTreePBEmpty: PohonBiner -> boolean
    isTreePBEmpty(P) bernilai True jika P adalah pohon biner kosong ().
    Basis/Rekurens: -

    Contoh:
    isTreePBEmpty(()) -> True
    isTreePBEmpty(P) -> False
    """
    # Realisasi
    return P == ()


def isOneElmtPB(P):
    """
    isOneElmtPB: PohonBiner -> boolean
    isOneElmtPB(P) bernilai True jika P hanya terdiri dari akar, yaitu sub
    pohon kiri dan sub pohon kanan P keduanya kosong.
    Basis/Rekurens: -

    Contoh:
    isOneElmtPB((1, (), ())) -> True
    isOneElmtPB(PL) -> False
    """
    # Realisasi
    return (not isTreePBEmpty(P)) and isTreePBEmpty(Left(P)) and isTreePBEmpty(Right(P))


def isPBExistLeft(P):
    """
    isPBExistLeft: PohonBiner -> boolean
    isPBExistLeft(P) bernilai True jika P memiliki sub pohon kiri yang
    tidak kosong.
    Basis/Rekurens: -

    Contoh:
    isPBExistLeft(P) -> True
    isPBExistLeft(PR) -> False
    """
    # Realisasi
    return (not isTreePBEmpty(P)) and (not isTreePBEmpty(Left(P)))


def isPBExistRight(P):
    """
    isPBExistRight: PohonBiner -> boolean
    isPBExistRight(P) bernilai True jika P memiliki sub pohon kanan yang
    tidak kosong.
    Basis/Rekurens: -

    Contoh:
    isPBExistRight(P) -> True
    isPBExistRight(PL) -> False
    """
    # Realisasi
    return (not isTreePBEmpty(P)) and (not isTreePBEmpty(Right(P)))


def isPBUnerLeft(P):
    """
    isPBUnerLeft: PohonBiner -> boolean
    isPBUnerLeft(P) bernilai True jika P hanya memiliki sub pohon kiri yang
    tidak kosong.
    Basis/Rekurens: -

    Contoh:
    isPBUnerLeft(PL) -> True
    isPBUnerLeft(P) -> False
    """
    # Realisasi
    return isPBExistLeft(P) and (not isPBExistRight(P))


def isPBUnerRight(P):
    """
    isPBUnerRight: PohonBiner -> boolean
    isPBUnerRight(P) bernilai True jika P hanya memiliki sub pohon kanan
    yang tidak kosong.
    Basis/Rekurens: -

    Contoh:
    isPBUnerRight(PR) -> True
    isPBUnerRight(P) -> False
    """
    # Realisasi
    return isPBExistRight(P) and (not isPBExistLeft(P))


def isBiner(P):
    """
    isBiner: PohonBiner -> boolean
    isBiner(P) bernilai True jika P memiliki sub pohon kiri dan kanan yang
    keduanya tidak kosong.
    Basis/Rekurens: -

    Contoh:
    isBiner(P) -> True
    isBiner(PL) -> False
    """
    # Realisasi
    return isPBExistLeft(P) and isPBExistRight(P)


# ------------------------------------------------------------------------------
# OPERATOR BANTU
# ------------------------------------------------------------------------------

def Konkat(L1, L2):
    """
    Konkat: list, list -> list
    Konkat(L1, L2) menggabungkan list L1 dan L2.
    """
    # Realisasi
    return L1 + L2


# ------------------------------------------------------------------------------
# CONTOH REALISASI FUNGSI OPERATOR POHON BINER (DARI MODUL)
# ------------------------------------------------------------------------------

def NBElmtPB(P):
    """
    NBElmtPB: PohonBiner -> integer >= 0
    NBElmtPB(P) memberikan banyaknya node dari pohon biner P.
    Basis: isTreePBEmpty(P) = 0
    Rekurens: NBElmtPB(P) = NBElmtPB(Left(P)) + 1 + NBElmtPB(Right(P))

    Contoh:
    NBElmtPB(P) -> 9
    NBElmtPB(()) -> 0
    NBElmtPB(PL) -> 3
    """
    # Realisasi
    if isTreePBEmpty(P):
        return 0
    else:
        return NBElmtPB(Left(P)) + 1 + NBElmtPB(Right(P))


def RepPrefixPB(P):
    """
    RepPrefixPB: PohonBiner -> list of elemen
    RepPrefixPB(P) memberikan representasi list dengan urutan akar, sub
    pohon kiri, lalu sub pohon kanan.
    Basis: isTreePBEmpty(P) = []
    Rekurens: RepPrefixPB(P) =
    Konso(Akar(P), Konkat(RepPrefixPB(Left(P)), RepPrefixPB(Right(P))))

    Contoh:
    RepPrefixPB(PL) -> [5, 4, 3]
    RepPrefixPB(()) -> []
    """
    # Realisasi
    if isTreePBEmpty(P):
        return []
    else:
        return Konso(Akar(P), Konkat(RepPrefixPB(Left(P)), RepPrefixPB(Right(P))))


# ==============================================================================
# TUGAS LATIHAN
# ==============================================================================

def NBDaunPB(P):
    """
    NBDaunPB: PohonBiner -> integer >= 0
    NBDaunPB(P) memberikan banyaknya daun dari pohon biner P.
    Basis 0: isTreePBEmpty(P) = 0
    Basis 1: isOneElmtPB(P) = 1
    Rekurens: NBDaunPB(P) = NBDaunPB(Left(P)) + NBDaunPB(Right(P))

    Contoh:
    NBDaunPB(P) -> 4
    NBDaunPB(()) -> 0
    NBDaunPB(PL) -> 1
    """
    # Realisasi
    if isTreePBEmpty(P):
        return 0
    elif isOneElmtPB(P):
        return 1
    else:
        return NBDaunPB(Left(P)) + NBDaunPB(Right(P))


def SumPB(P):
    """
    SumPB: PohonBiner -> integer
    SumPB(P) memberikan jumlah seluruh nilai elemen dari pohon biner P.
    Basis: isTreePBEmpty(P) = 0
    Rekurens: SumPB(P) = SumPB(Left(P)) + Akar(P) + SumPB(Right(P))

    Contoh:
    SumPB(P) -> 66
    SumPB(()) -> 0
    SumPB(PL) -> 12
    """
    # Realisasi
    if isTreePBEmpty(P):
        return 0
    else:
        return SumPB(Left(P)) + Akar(P) + SumPB(Right(P))


def IsMemberPB(P, X):
    """
    IsMemberPB: PohonBiner, elemen -> boolean
    IsMemberPB(P, X) bernilai True jika X merupakan salah satu elemen dari P.
    Basis: isTreePBEmpty(P) = False
    Rekurens: IsMemberPB(P, X) =
    Akar(P) == X or IsMemberPB(Left(P), X) or IsMemberPB(Right(P), X)

    Contoh:
    IsMemberPB(P, 7) -> True
    IsMemberPB(P, 5) -> False
    """
    # Realisasi
    if isTreePBEmpty(P):
        return False
    else:
        return (Akar(P) == X) or IsMemberPB(Left(P), X) or IsMemberPB(Right(P), X)


def TinggiPB(P):
    """
    TinggiPB: PohonBiner -> integer >= 0
    TinggiPB(P) memberikan banyaknya node pada lintasan terpanjang dari
    akar ke daun pohon biner P.
    Basis: isTreePBEmpty(P) = 0
    Rekurens: TinggiPB(P) = 1 + max(TinggiPB(Left(P)), TinggiPB(Right(P)))

    Contoh:
    TinggiPB(P) -> 4
    TinggiPB(PL) -> 3
    TinggiPB(()) -> 0
    """
    # Realisasi
    if isTreePBEmpty(P):
        return 0
    else:
        return 1 + max(TinggiPB(Left(P)), TinggiPB(Right(P)))


def MaxPB(P):
    """
    MaxPB: PohonBiner tidak kosong -> elemen
    MaxPB(P) memberikan nilai elemen terbesar dari pohon biner P.
    Basis: isOneElmtPB(P) = True, MaxPB(P) = Akar(P)
    Rekurens:
    isPBUnerLeft(P) = True: MaxPB(P) = max(Akar(P), MaxPB(Left(P)))
    isPBUnerRight(P) = True: MaxPB(P) = max(Akar(P), MaxPB(Right(P)))
    isBiner(P) = True: MaxPB(P) = max(Akar(P), MaxPB(Left(P)), MaxPB(Right(P)))

    Contoh:
    MaxPB(P) -> 14
    MaxPB(PL) -> 5
    """
    # Realisasi
    if isOneElmtPB(P):
        return Akar(P)
    elif isPBUnerLeft(P):
        return max(Akar(P), MaxPB(Left(P)))
    elif isPBUnerRight(P):
        return max(Akar(P), MaxPB(Right(P)))
    else:  # isBiner(P)
        return max(Akar(P), MaxPB(Left(P)), MaxPB(Right(P)))


def NBUnerPB(P):
    """
    NBUnerPB: PohonBiner -> integer >= 0
    NBUnerPB(P) memberikan banyaknya simpul yang memiliki tepat satu anak.
    Basis: isTreePBEmpty(P) = 0
    Rekurens:
    NBUnerPB(P) = 1 + NBUnerPB(Left(P)) + NBUnerPB(Right(P)),
    isPBUnerLeft(P) or isPBUnerRight(P)
    NBUnerPB(P) = NBUnerPB(Left(P)) + NBUnerPB(Right(P)),
    not (isPBUnerLeft(P) or isPBUnerRight(P))

    Contoh:
    NBUnerPB(P) -> 2
    NBUnerPB(PL) -> 2
    NBUnerPB(()) -> 0
    """
    # Realisasi
    if isTreePBEmpty(P):
        return 0
    elif isPBUnerLeft(P) or isPBUnerRight(P):
        return 1 + NBUnerPB(Left(P)) + NBUnerPB(Right(P))
    else:
        return NBUnerPB(Left(P)) + NBUnerPB(Right(P))


def NBElmtLevelPB(P, N):
    """
    NBElmtLevelPB: PohonBiner, integer >= 0 -> integer >= 0
    NBElmtLevelPB(P, N) memberikan banyaknya node pada level N dari P,
    dengan akar berada pada level 0.
    Basis 0: isTreePBEmpty(P) = 0
    Basis 1: (isTreePBEmpty(P) = False) and (N = 0), NBElmtLevelPB(P, N) = 1
    Rekurens: N > 0,
    NBElmtLevelPB(P, N) =
    NBElmtLevelPB(Left(P), N - 1) + NBElmtLevelPB(Right(P), N - 1)

    Contoh:
    NBElmtLevelPB(P, 0) -> 1
    NBElmtLevelPB(P, 2) -> 3
    NBElmtLevelPB((), 0) -> 0
    """
    # Realisasi
    if isTreePBEmpty(P):
        return 0
    elif N == 0:
        return 1
    else:
        return NBElmtLevelPB(Left(P), N - 1) + NBElmtLevelPB(Right(P), N - 1)


def LevelOfXPB(P, X):
    """
    LevelOfXPB: PohonBiner tidak kosong, elemen -> integer >= 1
    LevelOfXPB(P, X) memberikan level node X pada P. Prakondisi: X ada
    pada P dan nilai setiap node pada P unik; akar dihitung sebagai level 1.
    Basis: Akar(P) = X, LevelOfXPB(P, X) = 1
    Rekurens:
    IsMemberPB(Left(P), X) = True, LevelOfXPB(P, X) = 1 + LevelOfXPB(Left(P), X)
    IsMemberPB(Left(P), X) = False, LevelOfXPB(P, X) = 1 + LevelOfXPB(Right(P), X)

    Contoh:
    LevelOfXPB(P, 6) -> 3
    LevelOfXPB(PL, 4) -> 2
    """
    # Realisasi
    if isTreePBEmpty(P) or not IsMemberPB(P, X):
        return 0
    elif Akar(P) == X:
        return 1
    elif IsMemberPB(Left(P), X):
        return 1 + LevelOfXPB(Left(P), X)
    else:
        return 1 + LevelOfXPB(Right(P), X)


def IsSkewLeftPB(P):
    """
    IsSkewLeftPB: PohonBiner -> boolean
    IsSkewLeftPB(P) bernilai True jika setiap simpul bukan daun hanya
    memiliki anak kiri. Pohon kosong menghasilkan False.
    Basis 0: isTreePBEmpty(P) = False
    Basis 1: isOneElmtPB(P) = True
    Rekurens:
    isPBUnerLeft(P) = True, IsSkewLeftPB(P) = IsSkewLeftPB(Left(P))
    isPBUnerLeft(P) = False, IsSkewLeftPB(P) = False

    Contoh:
    IsSkewLeftPB(PL) -> True
    IsSkewLeftPB(P) -> False
    IsSkewLeftPB(()) -> False
    """
    # Realisasi
    if isTreePBEmpty(P):
        return False
    elif isOneElmtPB(P):
        return True
    elif isPBUnerLeft(P):
        return IsSkewLeftPB(Left(P))
    else:
        return False


def IsSkewRightPB(P):
    """
    IsSkewRightPB: PohonBiner -> boolean
    IsSkewRightPB(P) bernilai True jika setiap simpul bukan daun hanya
    memiliki anak kanan. Pohon kosong menghasilkan False.
    Basis 0: isTreePBEmpty(P) = False
    Basis 1: isOneElmtPB(P) = True
    Rekurens:
    isPBUnerRight(P) = True, IsSkewRightPB(P) = IsSkewRightPB(Right(P))
    isPBUnerRight(P) = False, IsSkewRightPB(P) = False

    Contoh:
    IsSkewRightPB(PR) -> True
    IsSkewRightPB(P) -> False
    IsSkewRightPB(()) -> False
    """
    # Realisasi
    if isTreePBEmpty(P):
        return False
    elif isOneElmtPB(P):
        return True
    elif isPBUnerRight(P):
        return IsSkewRightPB(Right(P))
    else:
        return False


def RepInfixPB(P):
    """
    RepInfixPB: PohonBiner -> list of elemen
    RepInfixPB(P) memberikan representasi list dengan urutan sub pohon
    kiri, akar, lalu sub pohon kanan.
    Basis: isTreePBEmpty(P) = []
    Rekurens: RepInfixPB(P) =
    Konkat(RepInfixPB(Left(P)), Konso(Akar(P), RepInfixPB(Right(P))))

    Contoh:
    RepInfixPB(PL) -> [3, 4, 5]
    RepInfixPB(()) -> []
    """
    # Realisasi
    if isTreePBEmpty(P):
        return []
    else:
        return Konkat(RepInfixPB(Left(P)), Konso(Akar(P), RepInfixPB(Right(P))))


def RepPostfixPB(P):
    """
    RepPostfixPB: PohonBiner -> list of elemen
    RepPostfixPB(P) memberikan representasi list dengan urutan sub pohon
    kiri, sub pohon kanan, lalu akar.
    Basis: isTreePBEmpty(P) = []
    Rekurens: RepPostfixPB(P) =
    Konkat(RepPostfixPB(Left(P)), Konkat(RepPostfixPB(Right(P)), [Akar(P)]))

    Contoh:
    RepPostfixPB(PL) -> [3, 4, 5]
    RepPostfixPB(()) -> []
    """
    # Realisasi
    if isTreePBEmpty(P):
        return []
    else:
        return Konkat(RepPostfixPB(Left(P)), Konkat(RepPostfixPB(Right(P)), [Akar(P)]))


def MakeListDaunPB(P):
    """
    MakeListDaunPB: PohonBiner -> list of elemen
    MakeListDaunPB(P) memberikan list semua daun pohon biner P dengan
    urutan dari kiri ke kanan.
    Basis 0: isTreePBEmpty(P) = []
    Basis 1: isOneElmtPB(P) = [Akar(P)]
    Rekurens: MakeListDaunPB(P) =
    Konkat(MakeListDaunPB(Left(P)), MakeListDaunPB(Right(P)))

    Contoh:
    MakeListDaunPB(P) -> [1, 4, 7, 13]
    MakeListDaunPB(PL) -> [3]
    MakeListDaunPB(()) -> []
    """
    # Realisasi
    if isTreePBEmpty(P):
        return []
    elif isOneElmtPB(P):
        return [Akar(P)]
    else:
        return Konkat(MakeListDaunPB(Left(P)), MakeListDaunPB(Right(P)))


# ==============================================================================
# APLIKASI
# ==============================================================================

P = (8,
        (3,
            (1,
                (),
                ()
            ),
            (6,
                (4,
                    (),
                    ()
                ),
                (7,
                    (),
                    ()
                )
            )
        ),
        (10,
            (),
            (14,
                (13,
                    (),
                    ()
                ),
                ()
            )
        )
    )

# pohon condong kiri
PL = (5,
        (4,
            (3,
                (),
                ()
            ),
            ()
        ),
        ()
    )

# pohon condong kanan
PR = (3,
        (),
        (4,
            (),
            (5,
                (),
                ()
            )
        )
    )

print("MakePB:", MakePB(1, (), ()))

print("Akar:", Akar(P))

print("Left:", Left(PL))

print("Right:", Right(PR))

print("isTreePBEmpty:", isTreePBEmpty(()), isTreePBEmpty(P))

print("isOneElmtPB:", isOneElmtPB((1, (), ())), isOneElmtPB(PL))

print("isPBExistLeft:", isPBExistLeft(P), isPBExistLeft(PR))

print("isPBExistRight:", isPBExistRight(P), isPBExistRight(PL))

print("isPBUnerLeft:", isPBUnerLeft(PL), isPBUnerLeft(P))

print("isPBUnerRight:", isPBUnerRight(PR), isPBUnerRight(P))

print("isBiner:", isBiner(P), isBiner(PL))

print("NBElmtPB:", NBElmtPB(P), NBElmtPB(()), NBElmtPB(PL))

print("RepPrefixPB:", RepPrefixPB(PL), RepPrefixPB(()))

print("NBDaunPB:", NBDaunPB(P), NBDaunPB(()), NBDaunPB(PL))

print("SumPB:", SumPB(P), SumPB(()), SumPB(PL))

print("IsMemberPB:", IsMemberPB(P, 7), IsMemberPB(P, 5))

print("TinggiPB:", TinggiPB(P), TinggiPB(PL), TinggiPB(()))

print("MaxPB:", MaxPB(P), MaxPB(PL))

print("NBUnerPB:", NBUnerPB(P), NBUnerPB(PL), NBUnerPB(()))

print("NBElmtLevelPB:", NBElmtLevelPB(P, 0), NBElmtLevelPB(P, 2), NBElmtLevelPB((), 0))

print("LevelOfXPB:", LevelOfXPB(P, 6), LevelOfXPB(PL, 4))

print("IsSkewLeftPB:", IsSkewLeftPB(PL), IsSkewLeftPB(P), IsSkewLeftPB(()))

print("IsSkewRightPB:", IsSkewRightPB(PR), IsSkewRightPB(P), IsSkewRightPB(()))

print("RepInfixPB:", RepInfixPB(PL), RepInfixPB(()))

print("RepPostfixPB:", RepPostfixPB(PL), RepPostfixPB(()))

print("MakeListDaunPB:", MakeListDaunPB(P), MakeListDaunPB(PL), MakeListDaunPB(()))