import cv2

# Goruntuyu nereye kaydettiysen yolunu ona gore ayarla:
# Orn: "images/ornek.jpg" veya "ornek.jpg"
IMG_PATH = "ornek.jpg"


def bolum_1_1_okuma_gosterme(img):
    # Goruntuyu yeni pencerede gosteriyorum
    cv2.imshow("1.1 - Ilk Pencere", img)
    # Bir tusa basana kadar bekliyorum
    cv2.waitKey(0)
    # Kopya olarak diske kaydediyorum
    cv2.imwrite("cikti_kopya.jpg", img)
    cv2.destroyAllWindows()


def bolum_1_2_yapi_ve_bgr(img):
    # Yukseklik, genislik ve kanal sayisini aliyorum
    h, w, c = img.shape
    print("Yukseklik:", h, "Genislik:", w, "Kanal:", c)

    # OpenCV renkleri BGR sirasinda tutar; sol ust piksele bakiyorum
    b, g, r = img[0, 0]
    print("Sol ust piksel -> B:", b, "G:", g, "R:", r)


def bolum_1_3_donusumler(img):
    # Gri tonlamaya ceviriyorum
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # 640x480 boyutuna getiriyorum
    resized = cv2.resize(img, (640, 480))
    # Satir [y1:y2] ve sutun [x1:x2] vererek kirpiyorum
    cropped = img[50:250, 100:350]
    # 1 parametresi yatay cevirir (0 dikey, -1 ikisi birden)
    flipped = cv2.flip(img, 1)

    cv2.imshow("1.3 - Gri", gray)
    cv2.imshow("1.3 - Boyutlanmis", resized)
    cv2.imshow("1.3 - Kirpilmis", cropped)
    cv2.imshow("1.3 - Cevrilmis", flipped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def bolum_1_4_cizim_yazi(img):
    canvas = img.copy()

    # Sol ust (0,0) baslangicli koordinatlarla cizgi, dikdortgen ve daire ciziyorum
    cv2.line(canvas, (50, 50), (200, 50), (255, 0, 0), 2)
    cv2.rectangle(canvas, (50, 80), (220, 200), (0, 255, 0), 2)
    cv2.circle(canvas, (135, 140), 25, (0, 0, 255), 2)

    # Turkce karakter kullanmadan ekrana yazi yaziyorum
    cv2.putText(
        canvas,
        "Test Cizimi",
        (50, 235),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2,
    )

    cv2.imshow("1.4 - Cizim ve Yazi", canvas)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def bolum_1_6_haar_yuz_tespiti(img):
    # Hazir on yuz Haar Cascade modelini yukluyorum
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        print("Cascade XML dosyasi yuklenemedi.")
        return

    out = img.copy()
    gray = cv2.cvtColor(out, cv2.COLOR_BGR2GRAY)

    # Goruntude yuz ariyorum; yakalamazsa minNeighbors degerini 3 yapabilirsin
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    print("Bulunan yuz sayisi:", len(faces))

    for (x, y, w, h) in faces:
        cv2.rectangle(out, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv2.imshow("1.6 - Haar Cascade Yuz Tespiti", out)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    img = cv2.imread(IMG_PATH)
    if img is None:
        print("Goruntu bulunamadi, IMG_PATH yolunu kontrol et:", IMG_PATH)
    else:
        bolum_1_1_okuma_gosterme(img)
        bolum_1_2_yapi_ve_bgr(img)
        bolum_1_3_donusumler(img)
        bolum_1_4_cizim_yazi(img)
        bolum_1_6_haar_yuz_tespiti(img)