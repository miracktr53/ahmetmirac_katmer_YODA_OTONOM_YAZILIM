# Her dort matematiksel islemi ayri bir fonksiyonda tanimliyorum ve sonucu donduruyorum
def topla(sayi1, sayi2):
    return sayi1 + sayi2


def cikar(sayi1, sayi2):
    return sayi1 - sayi2


def carp(sayi1, sayi2):
    return sayi1 * sayi2


def bol(sayi1, sayi2):
    # Sifira bolme durumunu kontrol edip program cokmesin diye None donduruyorum
    if sayi2 == 0:
        return None
    return sayi1 / sayi2


def sayi_al(mesaj):
    # Kullanici harf veya gecersiz ifade girerse uyari verip tekrar sayi istiyorum
    while True:
        girdi = input(mesaj).strip().replace(",", ".")
        try:
            return float(girdi)
        except ValueError:
            print("Hatali giris! Lutfen gecerli bir sayi girin.")


def menuyu_yazdir():
    print("\n--- Basit Hesap Makinesi ---")
    print("1 - Toplama (+)")
    print("2 - Cikarma (-)")
    print("3 - Carpma (*)")
    print("4 - Bolme (/)")
    print("gecmis - Yapilan islemleri goruntule")
    print("cikis - Programdan cik")


def gecmisi_yazdir(gecmis_listesi):
    if not gecmis_listesi:
        print("Henuz kayitli bir islem yok.")
        return

    print("\n--- Islem Gecmisi ---")
    for sira, kayit in enumerate(gecmis_listesi, start=1):
        print(f"{sira}. {kayit}")


def main():
    gecmis_listesi = []  # Yapilan islemleri sirasiyla tutacagim liste

    # Kullanici cikis yapana kadar menuyu donduruyorum
    while True:
        menuyu_yazdir()
        secim = input("Seciminiz: ").strip().lower()

        if secim == "cikis":
            print("Hesap makinesinden cikis yapildi.")
            break

        if secim == "gecmis":
            gecmisi_yazdir(gecmis_listesi)
            continue

        if secim not in ("1", "2", "3", "4"):
            print("Gecersiz secim! Lutfen 1-4 arasi bir secim, 'gecmis' veya 'cikis' yazin.")
            continue

        sayi1 = sayi_al("Birinci sayiyi girin: ")
        sayi2 = sayi_al("Ikinci sayiyi girin: ")

        if secim == "1":
            sonuc = topla(sayi1, sayi2)
            kayit = f"{sayi1:.2f} + {sayi2:.2f} = {sonuc:.2f}"
            print(f"Sonuc: {sonuc:.2f}")
            gecmis_listesi.append(kayit)

        elif secim == "2":
            sonuc = cikar(sayi1, sayi2)
            kayit = f"{sayi1:.2f} - {sayi2:.2f} = {sonuc:.2f}"
            print(f"Sonuc: {sonuc:.2f}")
            gecmis_listesi.append(kayit)

        elif secim == "3":
            sonuc = carp(sayi1, sayi2)
            kayit = f"{sayi1:.2f} * {sayi2:.2f} = {sonuc:.2f}"
            print(f"Sonuc: {sonuc:.2f}")
            gecmis_listesi.append(kayit)

        elif secim == "4":
            sonuc = bol(sayi1, sayi2)
            if sonuc is None:
                print("Hata: Bir sayi sifira bolunemez!")
                continue
            kayit = f"{sayi1:.2f} / {sayi2:.2f} = {sonuc:.2f}"
            print(f"Sonuc: {sonuc:.2f}")
            gecmis_listesi.append(kayit)


if __name__ == "__main__":
    main()