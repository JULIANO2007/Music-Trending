import time
import sys
import pygame

# Efek teks (pelan + titik-titik)
def print_with_delay(text, delay=0.12, dots=3):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    # Tambah titik-titik dramatis
    for _ in range(dots):
        sys.stdout.write(".")
        sys.stdout.flush()
        time.sleep(0.4)
    print()

def main():
    # Inisialisasi pygame mixer
    pygame.mixer.init()
    pygame.mixer.music.load("kamu cantik.mp3")
    pygame.mixer.music.play()

    # Lirik + timing (detik)
    lyrics = [
        (5.0, "Bukan karena make up di wajahmu"),
        (9.0, "Atau lipstik merah itu"),
        (13.0, "Lembut hati tutur kata"),
        (16.0, "Terciptalah cinta yang ku puja"),
        (21.0, "Tak peduli"),
        (25.0, "langit menertawakanku"),
        (31.0, "Kau mencuri"),
        (34.0, "hatiku"),
        (36.0, "mimpiku"),
        (37.5, "semua rinduku"),     # Naikin sedikit biar gak lambat ke reff
        (39.5, "Karena kamu cantik!"),# Masuk reff lebih cepat
        (40.5, "Kan ku beri segalanya apa yang ku punya"),
        (42.0, "Dan hatimu baik"),
        (45.0, "Sempurnalah duniaku saat kau di sisiku"),
        (55.0, "~~ I really really love you forever Ciaa ~~"),
    ]

    start_time = time.time()
    for target_time, line in lyrics:
        # Tunggu waktu lirik
        while time.time() - start_time < target_time:
            time.sleep(0.01)
        # Cetak lirik dengan efek pelan
        print_with_delay(line, delay=0.12, dots=2)

    # Tunggu sampai musik selesai
    while pygame.mixer.music.get_busy():
        time.sleep(1)

if __name__ == "__main__":
    main()
