def koreksi(jumlah_soal: int, jawaban_benar: int, jawaban_salah: int) -> int :
    return (jawaban_benar * 4) - jawaban_salah

print(koreksi(30, 20, 10))
