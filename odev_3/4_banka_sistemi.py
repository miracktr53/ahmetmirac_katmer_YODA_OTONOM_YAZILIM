import json  # Bonus: Hesap verilerini JSON dosyasina kaydedip geri yuklemek icin kullaniyorum
import os    # Kayit dosyasinin varligini kontrol etmek icin kullaniyorum

VERI_DOSYASI = "banka_verileri.json"


class Hesap:
    # Her banka hesabinin sahip adi, hesap numarasi, bakiyesi ve islem gecmisi var
    def __init__(self, sahip_adi, hesap_no, bakiye=0.0, islem_gecmisi=None):
        self.sahip_adi = sahip_adi
        self.hesap_no = str(hesap_no)
        self.bakiye = float(bakiye)
        # Liste varsayilan parametrede paylasilmasin diye bos liste olusturuyorum
        self.islem_gecmisi = list(islem_gecmisi) if islem_gecmisi is not None else []

    def gecmis_ekle(self, islem_turu, tutar):
        # Her islemde tur, tutar ve islem sonrasindaki bakiyeyi kayda aliyorum
        kayit = {
            "tur": islem_turu,
            "tutar": round(float(tutar), 2),
            "sonraki_bakiye": round(self.bakiye, 2),
        }
        self.islem_gecmisi.append(kayit)

    def para_yatir(self, tutar):
        # Negatif veya sifir tutar girilirse uyari verip islemi reddediyorum
        if tutar <= 0:
            print("Hata: Yatirilacak tutar 0'dan buyuk olmalidir.")
            return False

        self.bakiye += tutar
        self.gecmis_ekle("Para Yatirma", tutar)
        print(f"Islem basarili. Yeni bakiye: {self.bakiye:.2f} TL")
        return True

    def para_cek(self, tutar):
        # Negatif tutar ve bakiyeden fazla cekim durumlarini kontrol ediyorum
        if tutar <= 0:
            print("Hata: Cekilecek tutar 0'dan buyuk olmalidir.")
            return False
        if tutar > self.bakiye:
            print(f"Hata: Yetersiz bakiye! Mevcut bakiye: {self.bakiye:.2f} TL")
            return False

        self.bakiye -= tutar
        self.gecmis_ekle("Para Cekme", tutar)
        print(f"Islem basarili. Yeni bakiye: {self.bakiye:.2f} TL")
        return True

    def bakiye_goruntule(self):
        print(f"\n--- Hesap Bilgisi ---")
        print(f"Hesap No: {self.hesap_no}")
        print(f"Hesap Sahibi: {self.sahip_adi}")
        print(f"Guncel Bakiye: {self.bakiye:.2f} TL")

    def gecmisi_goruntule(self):
        print(f"\n--- {self.hesap_no} ({self.sahip_adi}) Islem Gecmisi ---")
        if not self.islem_gecmisi:
            print("Bu hesapta henuz islem yapilmamis.")
            return

        for sira, kayit in enumerate(self.islem_gecmisi, start=1):
            print(
                f"{sira}. {kayit['tur']} | Tutar: {kayit['tutar']:.2f} TL | "
                f"Islem Sonrasi Bakiye: {kayit['sonraki_bakiye']:.2f} TL"
            )

    def sozluge_cevir(self):
        # JSON kaydi icin nesne verisini sozluge donusturuyorum
        return {
            "sahip_adi": self.sahip_adi,
            "hesap_no": self.hesap_no,
            "bakiye": self.bakiye,
            "islem_gecmisi": self.islem_gecmisi,
        }

    @classmethod
    def sozlukten_olustur(cls, veri):
        # JSON'dan okunan sozlukten tekrar Hesap nesnesi uretiyorum
        return cls(
            sahip_adi=veri.get("sahip_adi", ""),
            hesap_no=veri.get("hesap_no", ""),
            bakiye=veri.get("bakiye", 0.0),
            islem_gecmisi=veri.get("islem_gecmisi", []),
        )


def tutar_al(mesaj):
    # Harf veya gecersiz metin girilirse program cokmeden tekrar istiyorum
    while True:
        girdi = input(mesaj).strip().replace(",", ".")
        try:
            return float(girdi)
        except ValueError:
            print("Hatali giris! Lutfen gecerli bir sayisal tutar girin.")


def hesap_bul(hesaplar, hesap_no):
    # Hesap numarasina gore ilgili Hesap nesnesini bulup donduruyorum
    aranan_no = str(hesap_no).strip()
    for hesap in hesaplar:
        if hesap.hesap_no == aranan_no:
            return hesap
    return None


def hesap_ac(hesaplar):
    sahip_adi = input("Hesap sahibinin adi soyadi: ").strip()
    if not sahip_adi:
        print("Hata: Hesap sahibi adi bos birakilamaz.")
        return

    hesap_no = input("Yeni hesap numarasi: ").strip()
    if not hesap_no:
        print("Hata: Hesap numarasi bos birakilamaz.")
        return

    if hesap_bul(hesaplar, hesap_no) is not None:
        print(f"Hata: '{hesap_no}' numarali hesap zaten mevcut!")
        return

    ilk_bakiye = tutar_al("Baslangic bakiyesi (0 icin 0 yazin): ")
    if ilk_bakiye < 0:
        print("Hata: Baslangic bakiyesi negatif olamaz.")
        return

    yeni_hesap = Hesap(sahip_adi=sahip_adi, hesap_no=hesap_no, bakiye=ilk_bakiye)
    if ilk_bakiye > 0:
        yeni_hesap.gecmis_ekle("Acilis Bakiyesi", ilk_bakiye)

    hesaplar.append(yeni_hesap)
    print(f"'{hesap_no}' numarali hesap {sahip_adi} adina acildi.")


def para_transfer_et(hesaplar):
    # Bonus: Iki hesap arasinda guvenli para transferi yapiyorum
    gonderen_no = input("Gonderen hesap numarasi: ").strip()
    gonderen = hesap_bul(hesaplar, gonderen_no)
    if gonderen is None:
        print(f"Hata: '{gonderen_no}' numarali gonderen hesap bulunamadi.")
        return

    alici_no = input("Alici hesap numarasi: ").strip()
    alici = hesap_bul(hesaplar, alici_no)
    if alici is None:
        print(f"Hata: '{alici_no}' numarali alici hesap bulunamadi.")
        return

    if gonderen.hesap_no == alici.hesap_no:
        print("Hata: Ayni hesaba transfer yapilamaz.")
        return

    tutar = tutar_al("Transfer edilecek tutar: ")
    if tutar <= 0:
        print("Hata: Transfer tutari 0'dan buyuk olmalidir.")
        return
    if tutar > gonderen.bakiye:
        print(f"Hata: Yetersiz bakiye! Gonderen bakiye: {gonderen.bakiye:.2f} TL")
        return

    gonderen.bakiye -= tutar
    alici.bakiye += tutar
    gonderen.gecmis_ekle(f"Transfer Gonderildi -> {alici.hesap_no}", tutar)
    alici.gecmis_ekle(f"Transfer Alindi <- {gonderen.hesap_no}", tutar)
    print(f"{tutar:.2f} TL, {gonderen.hesap_no} hesabindan {alici.hesap_no} hesabina aktarildi.")


def verileri_kaydet(hesaplar, dosya_adi=VERI_DOSYASI):
    # Bonus: Tum hesaplari ve gecmislerini JSON dosyasina yaziyorum
    veri_listesi = [hesap.sozluge_cevir() for hesap in hesaplar]
    with open(dosya_adi, "w", encoding="utf-8") as dosya:
        json.dump(veri_listesi, dosya, indent=2, ensure_ascii=False)


def verileri_yukle(dosya_adi=VERI_DOSYASI):
    # Bonus: Kayitli JSON dosyasi varsa hesaplari geri yukluyorum
    if not os.path.exists(dosya_adi):
        return []

    try:
        with open(dosya_adi, "r", encoding="utf-8") as dosya:
            veri_listesi = json.load(dosya)
        return [Hesap.sozlukten_olustur(veri) for veri in veri_listesi]
    except (json.JSONDecodeError, OSError):
        print("Uyari: Kayit dosyasi okunamadi, bos hesap listesi ile baslaniyor.")
        return []


def menuyu_yazdir():
    print("\n=== Banka Hesap Yonetim Sistemi ===")
    print("1 - Hesap Ac")
    print("2 - Para Yatir")
    print("3 - Para Cek")
    print("4 - Bakiye Goruntule")
    print("5 - Islem Gecmisini Goruntule")
    print("6 - Hesaplar Arasi Transfer (Bonus)")
    print("7 - Cikis ve Kaydet")


def main():
    hesaplar = verileri_yukle(VERI_DOSYASI)
    if hesaplar:
        print(f"{len(hesaplar)} adet kayitli hesap '{VERI_DOSYASI}' dosyasindan yuklendi.")

    while True:
        menuyu_yazdir()
        secim = input("Seciminiz (1-7): ").strip()

        if secim == "1":
            hesap_ac(hesaplar)
            verileri_kaydet(hesaplar)

        elif secim == "2":
            hesap_no = input("Hesap numarasi: ").strip()
            hesap = hesap_bul(hesaplar, hesap_no)
            if hesap is None:
                print(f"Hata: '{hesap_no}' numarali hesap bulunamadi.")
                continue
            tutar = tutar_al("Yatirilacak tutar: ")
            if hesap.para_yatir(tutar):
                verileri_kaydet(hesaplar)

        elif secim == "3":
            hesap_no = input("Hesap numarasi: ").strip()
            hesap = hesap_bul(hesaplar, hesap_no)
            if hesap is None:
                print(f"Hata: '{hesap_no}' numarali hesap bulunamadi.")
                continue
            tutar = tutar_al("Cekilecek tutar: ")
            if hesap.para_cek(tutar):
                verileri_kaydet(hesaplar)

        elif secim == "4":
            hesap_no = input("Hesap numarasi: ").strip()
            hesap = hesap_bul(hesaplar, hesap_no)
            if hesap is None:
                print(f"Hata: '{hesap_no}' numarali hesap bulunamadi.")
                continue
            hesap.bakiye_goruntule()

        elif secim == "5":
            hesap_no = input("Hesap numarasi: ").strip()
            hesap = hesap_bul(hesaplar, hesap_no)
            if hesap is None:
                print(f"Hata: '{hesap_no}' numarali hesap bulunamadi.")
                continue
            hesap.gecmisi_goruntule()

        elif secim == "6":
            para_transfer_et(hesaplar)
            verileri_kaydet(hesaplar)

        elif secim == "7":
            verileri_kaydet(hesaplar)
            print(f"Veriler '{VERI_DOSYASI}' dosyasina kaydedildi. Cikis yapiliyor...")
            break

        else:
            print("Gecersiz secim! Lutfen 1 ile 7 arasinda bir secenek girin.")


if __name__ == "__main__":
    main()