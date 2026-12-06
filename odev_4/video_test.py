import cv2

# Video dosyasinin yolunu veriyorum (kamera icin 0 yazilabilir)
cap = cv2.VideoCapture("test_video.mp4")

if not cap.isOpened():
    print("Video acilamadi, dosya adini kontrol et.")
else:
    while True:
        # Videodan siradaki kareyi okuyorum
        ret, frame = cap.read()
        if not ret:
            print("Video sona erdi veya kare okunamadi.")
            break

        cv2.imshow("1.5 - Video Kareleri", frame)

        # 'q' tusuna basinca donguden cikiyorum
        if (cv2.waitKey(25) & 0xFF) == ord("q"):
            break

    # Video kaynagini serbest birakip pencereleri kapatiyorum
    cap.release()
    cv2.destroyAllWindows() 