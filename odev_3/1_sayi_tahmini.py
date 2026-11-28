import random  # 1-100 arasi rastgele sayi secmek icin modulu aliyorum


def hedef_sayi_uret():
    # 1 ile 100 (ikisi de dahil) arasinda rastgele tam sayi uretip donduruyorum
    return random.randint(1, 100)


def tahmin_al(deneme_no, max_hak):
    # Gecerli bir 1-100 arasi tam sayi gelene kadar kullanicidan girdi istiyorum
    while True:
        girdi = input(f"[{deneme_no}/{max_hak}] Tahmininiz (1-100): ").strip()

        # Kullanici harf veya gecersiz metin girerse program cokmesin diye ValueError yakaliyorum
        try:
            tahmin = int(girdi)
        except ValueError:
            print("Hatali giris! Lutfen sayi veya harf yerine gecerli bir tam sayi girin.")
            continue

        # 1-100 araligi disinda sayi girilirse hak yemeden uyari veriyorum
        if tahmin < 1 or tahmin > 100:
            print("Sayi 1 ile 100 arasinda olmalidir. Tekrar deneyin.")
            continue

        return tahmin


def tek_oyun_oyna(max_hak=10):
    hedef = hedef_sayi_uret()
    print("\n1 ile 100 arasinda bir sayi tuttum. Bakalim kac denemede bulacaksin!")
    print(f"Toplam {max_hak} tahmin hakkin var.")

    for deneme in range(1, max_hak + 1):
        tahmin = tahmin_al(deneme, max_hak)

        if tahmin == hedef:
            print(f"Tebrikler! {deneme}. denemede sayiyi buldun.")
            return
        elif tahmin < hedef:
            print("Daha YUKSEK bir sayi dene.")
        else:
            print("Daha DUSUK bir sayi dene.")

    # Tum haklar bitince tutulan sayiyi ekrana yazdiriyorum
    print(f"Tahmin hakkin bitti! Tuttugum sayi: {hedef}")


def tekrar_oynamak_ister_mi():
    # Oyun bitince kullaniciya tekrar oynamak isteyip istemedigini soruyorum
    while True:
        cevap = input("\nTekrar oynamak ister misin? (e/h): ").strip().lower()
        if cevap in ("e", "evet"):
            return True
        elif cevap in ("h", "hayir"):
            return False
        else:
            print("Lutfen 'e' veya 'h' girin.")


def main():
    # Kullanici cikis yapana kadar oyun dongusunu surduruyorum
    while True:
        tek_oyun_oyna(max_hak=10)
        if not tekrar_oynamak_ister_mi():
            print("Oyun sonlandirildi, gorusmek uzere!")
            break


if __name__ == "__main__":
    main()