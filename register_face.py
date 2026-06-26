
import cv2, os

name = input("Enter person's name: ").strip()
path = os.path.join("dataset", name)
os.makedirs(path, exist_ok=True)

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
print("Camera opened:", cam.isOpened())
count = 0
while True:
    ret, frame = cam.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x,y,w,h) in faces:
        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (100,100))
        count += 1
        cv2.imwrite(os.path.join(path, f"{count}.jpg"), face)
        cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),2)

    cv2.imshow("Register Face", frame)

    if cv2.waitKey(1) == ord('q') or count >= 30:
        break

cam.release()
cv2.destroyAllWindows()
print("Saved", count, "images.")
