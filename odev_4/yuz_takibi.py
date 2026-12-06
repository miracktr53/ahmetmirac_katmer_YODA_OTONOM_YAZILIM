from collections import deque
import time
import cv2

VIDEO_PATH = "test_video.mp4"


def main():
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        print("Haar Cascade XML dosyasi yuklenemedi.")
        return

    cap = cv2.VideoCapture(VIDEO_PATH)
    if not cap.isOpened():
        print("Video acilamadi, dosya adini kontrol et:", VIDEO_PATH)
        return

    # Yuz merkezinin son noktalarini tutarak hareket izi cizer
    trail = deque(maxlen=25)
    tracking_start = None
    last_seen_time = None

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Video bitti veya okunamadi.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(60, 60),
        )

        now = time.time()
        if len(faces) > 0:
            if tracking_start is None:
                tracking_start = now
            last_seen_time = now

            # En buyuk yuzu ana hedef alip merkezini izler
            x, y, w, h = max(faces, key=lambda box: box[2] * box[3])
            center = (x + w // 2, y + h // 2)
            trail.append(center)

            for fx, fy, fw, fh in faces:
                cv2.rectangle(frame, (fx, fy), (fx + fw, fy + fh), (0, 255, 0), 2)

            cv2.circle(frame, center, 5, (0, 0, 255), -1)
        else:
            # Yuz 0.8 saniyeden uzun gorunmezse takip sayacini sifirlar
            if last_seen_time is not None and (now - last_seen_time) > 0.8:
                tracking_start = None
                trail.clear()

        # Hareket izi cizgisi
        for i in range(1, len(trail)):
            if trail[i - 1] is None or trail[i] is None:
                continue
            cv2.line(frame, trail[i - 1], trail[i], (255, 200, 0), 2)

        elapsed = (now - tracking_start) if tracking_start is not None else 0.0
        cv2.putText(
            frame,
            f"Yuz Sayisi: {len(faces)} | Takip Suresi: {elapsed:.1f}s",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.75,
            (0, 255, 255),
            2,
        )

        cv2.imshow("Bolum 2 - Yuz Takibi (Cikis: q)", frame)

        if (cv2.waitKey(25) & 0xFF) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()