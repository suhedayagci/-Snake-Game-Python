import pygame
import sys
import random

# Pygame'i başlat
pygame.init()
pygame.mixer.init()

yem_sesi = pygame.mixer.Sound("yeni_yem.mp3")
game_over_sesi = pygame.mixer.Sound("game_over_sesi.wav")

# Tam ekran oluştur
ekran = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

# Gerçek ekran boyutlarını al
GENISLIK, YUKSEKLIK = ekran.get_size()

# Üst başlık alanının yüksekliği
UST_ALAN = 70

# Oyun alanının ızgara ölçüleri
BASLANGIC_Y = 80
IZGARA_GENISLIK = (GENISLIK // 20) * 20
IZGARA_YUKSEKLIK = ((YUKSEKLIK - BASLANGIC_Y) // 20) * 20

# Yılanın başlangıç konumu
yilan_x = (GENISLIK // 2 // 20) * 20
yilan_y = (YUKSEKLIK // 2 // 20) * 20

# Yılanın boyutu
yilan_boyut = 20

# Yılanın rengi
YILAN_RENGI = (219, 163, 184)

# Yem özellikleri
YEM_RENGI = (255, 80, 80)

UST_RENK = (39, 72, 25)
CIZGI_RENK = (39, 72, 25)

# Arayüz renkleri
ARKA_PLAN = (186, 221, 131)
BEYAZ = (255, 255, 255)

yem_x = random.randrange(0, IZGARA_GENISLIK, 20)
yem_y = BASLANGIC_Y + random.randrange(0, IZGARA_YUKSEKLIK, 20)

# Yılanın gövdesi
yilan_govdesi = [
    (yilan_x, yilan_y),
    (yilan_x - 20, yilan_y),
    (yilan_x - 40, yilan_y)
]

uzunluk = 3

# Skor
skor = 0
en_yuksek_skor = 0
oyun_bitti = False
oyun_basladi = False

# Yılanın hareket ayarları
hiz = 20
dx = 0
dy = 0

# Oyun hızı
saat = pygame.time.Clock()

# Pencerenin başlığı
pygame.display.set_caption("Snake Game")

# Yazı tipleri
baslik_fontu = pygame.font.SysFont("Arial", 48, bold=True)
skor_fontu = pygame.font.SysFont("Arial", 30, bold=True)

# Yazı tipi
font = pygame.font.SysFont("Arial", 30)

# Başlangıç ekranı ayarları
menu_fontu = pygame.font.SysFont("Arial", 70, bold=True)
buton_fontu = pygame.font.SysFont("Arial", 40, bold=True)

play_buton = pygame.Rect(
    GENISLIK // 2 - 120,
    YUKSEKLIK // 2 + 50,
    240,
    80
)

BUTON_RENK = (39, 72, 25)

# Oyun döngüsü
while True:

    for event in pygame.event.get():

        if event.type == pygame.MOUSEBUTTONDOWN:

            if not oyun_basladi and play_buton.collidepoint(event.pos):
                oyun_basladi = True

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

            # Oyun bittiyse R ile yeniden başlat
            if oyun_bitti and event.key == pygame.K_r:

                yilan_x = (GENISLIK // 2 // 20) * 20
                yilan_y = (YUKSEKLIK // 2 // 20) * 20

                yilan_govdesi = [
                    (yilan_x, yilan_y),
                    (yilan_x - 20, yilan_y),
                    (yilan_x - 40, yilan_y)
                ]

                uzunluk = 3
                skor = 0

                dx = 0
                dy = 0

                oyun_bitti = False

                # Yeni yem oluştur
                while True:
                    yem_x = random.randrange(
                        0, IZGARA_GENISLIK, 20
                    )
                    yem_y = BASLANGIC_Y + random.randrange(
                        0, IZGARA_YUKSEKLIK, 20
                    )

                    if (yem_x, yem_y) not in yilan_govdesi:
                        break

            if oyun_basladi and not oyun_bitti:

                if event.key == pygame.K_UP:
                    dx = 0
                    dy = -hiz

                elif event.key == pygame.K_DOWN:
                    dx = 0
                    dy = hiz

                elif event.key == pygame.K_LEFT:
                    dx = -hiz
                    dy = 0

                elif event.key == pygame.K_RIGHT:
                    dx = hiz
                    dy = 0

    # Yılan hareket ediyorsa
    if oyun_basladi and not oyun_bitti and (dx != 0 or dy != 0):

        yeni_x = (yilan_x + dx) % IZGARA_GENISLIK

        yeni_y = BASLANGIC_Y + (
            (yilan_y - BASLANGIC_Y + dy) % IZGARA_YUKSEKLIK
        )

        yeni_bas = (yeni_x, yeni_y)

        # Yem kontrolü
        yem_yendi = yeni_bas == (yem_x, yem_y)

        # Kendine çarpma kontrolü
        kontrol_govdesi = (
            yilan_govdesi if yem_yendi
            else yilan_govdesi[:-1]
        )

        if yeni_bas in kontrol_govdesi:
            oyun_bitti = True
            game_over_sesi.play()

        else:

            # Yeni başı ekle
            yilan_govdesi.insert(0, yeni_bas)

            if yem_yendi:

                uzunluk += 1
                skor += 10
                yem_sesi.play()
                if skor > en_yuksek_skor:
                    en_yuksek_skor = skor

                # Yeni yem oluştur
                while True:

                    yem_x = random.randrange(
                        0, IZGARA_GENISLIK, 20
                    )

                    yem_y = BASLANGIC_Y + random.randrange(
                        0, IZGARA_YUKSEKLIK, 20
                    )

                    if (yem_x, yem_y) not in yilan_govdesi:
                        break

            else:
                yilan_govdesi.pop()

            yilan_x, yilan_y = yeni_bas

        # BAŞLANGIÇ EKRANI
    if not oyun_basladi:

        ekran.fill(ARKA_PLAN)

        menu_baslik = menu_fontu.render(
            "SNAKE GAME", True, UST_RENK
        )

        ekran.blit(
            menu_baslik,
            (GENISLIK // 2 - menu_baslik.get_width() // 2,
             YUKSEKLIK // 2 - 100)
        )

        pygame.draw.rect(
            ekran,
            BUTON_RENK,
            play_buton,
            border_radius=20
        )

        play_yazisi = buton_fontu.render(
            "PLAY", True, BEYAZ
        )

        ekran.blit(
            play_yazisi,
            (GENISLIK // 2 - play_yazisi.get_width() // 2,
             YUKSEKLIK // 2 + 65)
        )

    # GAME OVER EKRANI
    elif oyun_bitti:

        ekran.fill(ARKA_PLAN)

        karartma = pygame.Surface(
            (GENISLIK, YUKSEKLIK),
            pygame.SRCALPHA
        )

        karartma.fill((0, 0, 0, 120))
        ekran.blit(karartma, (0, 0))

        panel = pygame.Rect(
            GENISLIK // 2 - 250,
            YUKSEKLIK // 2 - 160,
            500,
            320
        )

        pygame.draw.rect(
            ekran,
            UST_RENK,
            panel,
            border_radius=25
        )

        buyuk_font = pygame.font.SysFont(None, 80)
        kucuk_font = pygame.font.SysFont(None, 40)

        game_over = buyuk_font.render(
            "GAME OVER", True, BEYAZ
        )

        son_skor = kucuk_font.render(
            f"Skor: {skor}", True, BEYAZ
        )

        yeniden_baslat = kucuk_font.render(
            "R - Yeniden Baslat", True, BEYAZ
        )

        ekran.blit(
            game_over,
            (GENISLIK // 2 - game_over.get_width() // 2,
             YUKSEKLIK // 2 - 100)
        )

        ekran.blit(
            son_skor,
            (GENISLIK // 2 - son_skor.get_width() // 2,
             YUKSEKLIK // 2 - 20)
        )

        ekran.blit(
            yeniden_baslat,
            (GENISLIK // 2 - yeniden_baslat.get_width() // 2,
             YUKSEKLIK // 2 + 60)
        )

    # NORMAL OYUN EKRANI
    else:

        ekran.fill(ARKA_PLAN)

        pygame.draw.rect(
            ekran,
            UST_RENK,
            (0, 0, GENISLIK, 70)
        )

        pygame.draw.line(
            ekran,
            UST_RENK,
            (0, 70),
            (GENISLIK, 70),
            4
        )

    # Yemi çiz
    pygame.draw.circle(
        ekran,
        YEM_RENGI,
        (yem_x + 10, yem_y + 10),
        9
    )

    # Yemin parlak noktası
    pygame.draw.circle(
        ekran,
        (255, 180, 180),
        (yem_x + 7, yem_y + 7),
        3
    )

        # Yılanın gövdesi
    for parca in yilan_govdesi[1:]:
        pygame.draw.rect(
            ekran,
            YILAN_RENGI,
            (parca[0], parca[1], yilan_boyut, yilan_boyut),
            border_radius=5
        )

        # Yılanın kafası
        kafa_x, kafa_y = yilan_govdesi[0]

        pygame.draw.rect(
            ekran,
            YILAN_RENGI,
            (kafa_x, kafa_y, yilan_boyut, yilan_boyut),
            border_radius=7
        )

        # Gözler
        if dx > 0:  # Sağa
            gozler = [(kafa_x + 13, kafa_y + 5),
                    (kafa_x + 13, kafa_y + 13)]

        elif dx < 0:  # Sola
            gozler = [(kafa_x + 5, kafa_y + 5),
                    (kafa_x + 5, kafa_y + 13)]

        elif dy < 0:  # Yukarı
            gozler = [(kafa_x + 5, kafa_y + 5),
                    (kafa_x + 13, kafa_y + 5)]

        else:  # Aşağı
            gozler = [(kafa_x + 5, kafa_y + 13),
                    (kafa_x + 13, kafa_y + 13)]

        for goz in gozler:
            pygame.draw.circle(
                ekran,
                BEYAZ,
                goz,
                3
            )

            pygame.draw.circle(
                ekran,
                (30, 30, 30),
                goz,
                1
            )

        # Skor
        skor_yazisi = font.render(
            f"SKOR: {skor}", True, BEYAZ
        )

        ekran.blit(skor_yazisi, (10, 10))

        # En yüksek skor
        rekor_yazisi = font.render(
            f"EN YUKSEK: {en_yuksek_skor}", True, BEYAZ
        )

        ekran.blit(
            rekor_yazisi,
            (GENISLIK - rekor_yazisi.get_width() - 10, 10)
        )

        # Başlık
        baslik_yazisi = baslik_fontu.render(
            "Snake Game", True, BEYAZ
        )

        ekran.blit(
            baslik_yazisi,
            (GENISLIK // 2 - baslik_yazisi.get_width() // 2, 5)
        )

    pygame.display.update()
    saat.tick(10)