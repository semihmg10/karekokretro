import math
import pygame
import random

# Retro Arcade Stilindeki Kareköklü İfadeler Oyunu
# Pixel fontlar, neon renkler, taramalı arka plan ve arcade butonları içerir.
# 4 seçenekli yapı korunmuştur.

pygame.init()

# --- RENKLER (Retro Neon Paleti) ---
SIYAH = (0, 0, 0)
NEON_MAVI = (0, 255, 255)
NEON_PEMBE = (255, 0, 128)
NEON_SARI = (255, 255, 0)
NEON_YESIL = (0, 255, 100)
KOYU_MAVI = (10, 10, 40)
GRI = (200, 200, 200)

# Ekran
GENISLIK, YUKSEKLIK = 1200, 800
pencere = pygame.display.set_mode((GENISLIK, YUKSEKLIK))
png = pygame
pygame.display.set_caption("RETRO ARCADE • Kareköklü İfadeler")

# Saat
saat = pygame.time.Clock()

# Retro font
font_buyuk = pygame.font.Font(None, 120)
font_orta = pygame.font.Font(None, 70)
font_kucuk = pygame.font.Font(None, 40)

# Arka plan tarama efekti
def arcade_arka_plan():
    pencere.fill(KOYU_MAVI)
    for i in range(0, YUKSEKLIK, 8):
        renk = (i % 16) * 10
        pygame.draw.line(pencere, (0, renk, renk), (0, i), (GENISLIK, i))

# Parlak arc buton
def arcade_buton(metin, x, y, w, h, renk, parlak_renk):
    fare = pygame.mouse.get_pos()
    tik = pygame.mouse.get_pressed()
    uzerinde = x < fare[0] < x + w and y < fare[1] < y + h

    pygame.draw.rect(pencere, parlak_renk if uzerinde else renk, (x, y, w, h), border_radius=20)
    pygame.draw.rect(pencere, SIYAH, (x, y, w, h), 4, border_radius=20)

    yazi = font_kucuk.render(metin, True, SIYAH)
    pencere.blit(yazi, (x + w/2 - yazi.get_width()/2, y + h/2 - yazi.get_height()/2))

    return uzerinde and tik[0]

# Matematik fonksiyonu
def karekok_sadelestir(sayi):
    c = []
    for a in range(1, int(math.sqrt(sayi)) + 1):
        b = sayi // (a * a)
        if a * a * b == sayi:
            c.append((a, b))
    return c

# --- Zorluklar ---
ZORLUK = {
    "KOLAY": {"puan": 5, "sayilar": [8, 12, 18, 20, 24, 27, 32, 48]},
    "ORTA": {"puan": 7, "sayilar": [54, 63, 72, 75, 98, 108, 125]},
    "ZOR": {"puan": 10, "sayilar": [162, 180, 192, 242, 288, 338, 450]}
}

# Soru oluştur
def soru_olustur(z):
    sayi = random.choice(ZORLUK[z]["sayilar"])
    dogru = karekok_sadelestir(sayi)[-1]
    return sayi, dogru

# Yanlış seçenek oluştur
def yanlislar(dogru):
    a, b = dogru
    sec = []
    adaylar = [(a+1, b), (a, b+1), (a+2, b+1), (a+1, b+2)]
    for x in adaylar:
        if x != dogru:
            sec.append(x)
    return sec[:3]

# Oyun değişkenleri
durum = "MENU"
secilen = None
sayi = 0
dogru = (1, 1)
secenekler = []
puan = 0
toplam = 0
geri = None
geri_zaman = 0

# --- ANA DÖNGÜ ---
calis = True
while calis:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            calis = False

    arcade_arka_plan()

    # ----------- ANA MENÜ -----------
    if durum == "MENU":
        yazi = font_buyuk.render("RETRO ARCADE", True, NEON_PEMBE)
        pencere.blit(yazi, (320, 120))

        yazi2 = font_orta.render("Kareköklü İfadeler", True, NEON_YESIL)
        pencere.blit(yazi2, (350, 250))

        if arcade_buton("BAŞLA", 450, 450, 300, 100, NEON_MAVI, NEON_SARI):
            durum = "ZORLUK"
            pygame.time.wait(150)

    # ----------- ZORLUK -----------
    elif durum == "ZORLUK":
        pencere.blit(font_buyuk.render("SEVİYE SEÇ", True, NEON_SARI), (350, 120))

        if arcade_buton("KOLAY", 400, 320, 400, 90, NEON_YESIL, NEON_SARI):
            secilen = "KOLAY"
            durum = "OYUN"
        if arcade_buton("ORTA", 400, 430, 400, 90, NEON_MAVI, NEON_SARI):
            secilen = "ORTA"
            durum = "OYUN"
        if arcade_buton("ZOR", 400, 540, 400, 90, NEON_PEMBE, NEON_SARI):
            secilen = "ZOR"
            durum = "OYUN"

        pygame.time.wait(150)

    # ----------- OYUN -----------
    elif durum == "OYUN":
        if geri is None:
            sayi, dogru = soru_olustur(secilen)
            yan = yanlislar(dogru)
            secenekler = [dogru] + yan
            random.shuffle(secenekler)
            geri = "bekle"

        pencere.blit(font_buyuk.render(f"√{sayi}", True, NEON_SARI), (480, 120))
        pencere.blit(font_orta.render("Sadeleştirilmiş halini seç!", True, NEON_MAVI), (300, 240))

        # Seçenek kutuları
        for i, (a, b) in enumerate(secenekler):
            yazi = f"{a}√{b}" if a > 1 else f"√{b}"
            x = 250 + (i % 2) * 400
            y = 380 + (i // 2) * 150

            if arcade_buton(yazi, x, y, 300, 100, NEON_PEMBE, NEON_SARI):
                if (a, b) == dogru:
                    puan += ZORLUK[secilen]["puan"]
                    geri = "dogru"
                else:
                    geri = "yanlis"
                geri_zaman = pygame.time.get_ticks()

        # Geri bildirim
        if geri in ["dogru", "yanlis"]:
            renk = NEON_YESIL if geri == "dogru" else NEON_PEMBE
            mesaj = "DOĞRU!" if geri == "dogru" else f"YANLIŞ! Doğru: {dogru[0]}√{dogru[1]}"
            pencere.blit(font_orta.render(mesaj, True, renk), (350, 700))

            if pygame.time.get_ticks() - geri_zaman > 1200:
                geri = None

    pygame.display.flip()
    saat.tick(60)

pygame.quit()
