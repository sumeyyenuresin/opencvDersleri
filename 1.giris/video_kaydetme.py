import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

fileName = r"C:\Users\sümeyyenur esin\OneDrive\Desktop\opencv dersleri\kayit.avi"
fourcc = cv2.VideoWriter_fourcc(*'XVID')
fps = 20.0

# Kamera açıldıysa genişlik ve yükseklik alır
ret, frame = cap.read()
if not ret:
    print("Kamera açılamadı.")
    exit()

frame_height, frame_width = frame.shape[:2]
frame_size = (frame_width, frame_height)

# Video kaydedici nesnesi oluşturur
videoFileOutput = cv2.VideoWriter(fileName, fourcc, fps, frame_size)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # Aynalama yapar
    videoFileOutput.write(frame)  
    cv2.imshow("Webcam Live", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
videoFileOutput.release()
cv2.destroyAllWindows()
