DOSYA_ADI = "surus_verisi.csv"
CIKTI_DOSYASI = "sonuc.txt"
HIZ_LIMITI = 30.0


def veriyi_oku_ve_temizle(dosya_adi):
    # Dosyadan olcumleri okuyup bos hiz satirlarini ayri sayan fonksiyon
    toplam_olcum = 0
    eksik_olcum = 0
    gecerli_veriler = []  # (zaman_s, hiz_kmh) ikililerini tutacagim liste

    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        satirlar = dosya.readlines()

    # Ilk satir sutun basligi oldugu icin satirlar[1:] uzerinden donuyorum
    for satir in satirlar[1:]:
        temiz_satir = satir.strip()
        if not temiz_satir:
            continue

        toplam_olcum += 1
        parcalar = temiz_satir.split(",")

        # Guzelce kirpilmis zaman ve hiz degerlerini aliyorum
        zaman_str = parcalar[0].strip() if len(parcalar) > 0 else ""
        hiz_str = parcalar[1].strip() if len(parcalar) > 1 else ""

        # Hiz degeri bossa hesaplamaya dahil etmeden eksik sayacini artiriyorum
        if hiz_str == "":
            eksik_olcum += 1
            continue

        zaman = float(zaman_str)
        hiz = float(hiz_str)
        gecerli_veriler.append((zaman, hiz))

    return toplam_olcum, eksik_olcum, gecerli_veriler


def ortalama_hiz_hesapla(gecerli_veriler):
    # Gecerli hiz olcumlerinin ortalamasini donduruyorum
    if not gecerli_veriler:
        return 0.0
    toplam_hiz = sum(hiz for _, hiz in gecerli_veriler)
    return toplam_hiz / len(gecerli_veriler)


def maksimum_hiz_hesapla(gecerli_veriler):
    # En yuksek hizi ve bu hiza ilk ulasilan saniyeyi donduruyorum
    if not gecerli_veriler:
        return 0.0, None

    max_zaman, max_hiz = gecerli_veriler[0]
    for zaman, hiz in gecerli_veriler[1:]:
        if hiz > max_hiz:
            max_hiz = hiz
            max_zaman = zaman

    return max_hiz, max_zaman


def durma_suresi_hesapla(gecerli_veriler):
    # Hizin 0.0 oldugu olcum sayisini (1 sn aralikla saniye cinsinden) buluyorum
    durma_sayisi = 0
    for _, hiz in gecerli_veriler:
        if hiz == 0.0:
            durma_sayisi += 1
    return durma_sayisi


def hiz_limiti_asim_sayisi(gecerli_veriler, limit=HIZ_LIMITI):
    # Belirlenen hiz limitinin (varsayilan 30 km/h) asildigi olcum sayisini buluyorum
    asim_sayisi = 0
    for _, hiz in gecerli_veriler:
        if hiz > limit:
            asim_sayisi += 1
    return asim_sayisi


def yaklasik_mesafe_hesapla(gecerli_veriler):
    # Bonus: Her 1 saniyelik olcumdeki hizi 3.6'ya bolup m/s'ye cevirerek topluyorum
    toplam_metre = 0.0
    for _, hiz in gecerli_veriler:
        hiz_ms = hiz / 3.6
        toplam_metre += hiz_ms
    return toplam_metre


def raporu_olustur(toplam_olcum, eksik_olcum, ort_hiz, max_hiz, max_zaman, durma_sn, asim_sayisi, mesafe_m):
    # Ekrana ve sonuc.txt dosyasina yazilacak metni tek yerde hazirliyorum
    max_zaman_metin = f"{max_zaman:g}. saniye" if max_zaman is not None else "Bulunamadi"
    satirlar = [
        "=== SURUS VERISI ANALIZ RAPORU ===",
        f"Toplam olcum sayisi: {toplam_olcum}",
        f"Eksik (bos) olcum sayisi: {eksik_olcum}",
        f"Gecerli olcum sayisi: {toplam_olcum - eksik_olcum}",
        f"Ortalama hiz: {ort_hiz:.2f} km/h",
        f"Maksimum hiz: {max_hiz:.2f} km/h ({max_zaman_metin})",
        f"Durma suresi (hiz = 0): {durma_sn} saniye",
        f"Hiz limitini ({HIZ_LIMITI:.0f} km/h) asan olcum sayisi: {asim_sayisi}",
        f"Yaklasik kat edilen mesafe (Bonus): {mesafe_m:.2f} m",
    ]
    return "\n".join(satirlar)


def raporu_kaydet(rapor_metni, cikti_dosyasi=CIKTI_DOSYASI):
    # Analiz sonuclarini sonuc.txt dosyasina yaziyorum
    with open(cikti_dosyasi, "w", encoding="utf-8") as dosya:
        dosya.write(rapor_metni + "\n")


def main():
    # Dosya bulunamazsa program cokmesin diye FileNotFoundError yakaliyorum
    try:
        toplam_olcum, eksik_olcum, gecerli_veriler = veriyi_oku_ve_temizle(DOSYA_ADI)
    except FileNotFoundError:
        print(f"Hata: '{DOSYA_ADI}' dosyasi bulunamadi! Dosyanin ayni klasorde oldugundan emin olun.")
        return
    except ValueError as hata:
        print(f"Veri okuma hatasi: Sayisal deger donusturulemedi ({hata}).")
        return

    ort_hiz = ortalama_hiz_hesapla(gecerli_veriler)
    max_hiz, max_zaman = maksimum_hiz_hesapla(gecerli_veriler)
    durma_sn = durma_suresi_hesapla(gecerli_veriler)
    asim_sayisi = hiz_limiti_asim_sayisi(gecerli_veriler, HIZ_LIMITI)
    mesafe_m = yaklasik_mesafe_hesapla(gecerli_veriler)

    rapor = raporu_olustur(
        toplam_olcum,
        eksik_olcum,
        ort_hiz,
        max_hiz,
        max_zaman,
        durma_sn,
        asim_sayisi,
        mesafe_m,
    )

    print("\n" + rapor)
    raporu_kaydet(rapor, CIKTI_DOSYASI)
    print(f"\nSonuclar '{CIKTI_DOSYASI}' dosyasina kaydedildi.")


if __name__ == "__main__":
    main()