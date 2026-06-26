
import cv2, joblib, numpy as np, pandas as pd, os
from datetime import datetime
print("RECOGNIZE FILE IS RUNNING")
pca = joblib.load("model/pca_model.pkl")
train_features = joblib.load("model/features.pkl")
labels = joblib.load("model/labels.pkl")
names = joblib.load("model/names.pkl")

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

if not os.path.exists("attendance.csv"):
    pd.DataFrame(columns=["Name","Date","Time"]).to_csv("attendance.csv", index=False)

cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
print("Camera opened:", cam.isOpened())

while True:
    ret, frame = cam.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray,1.3,5)

    for (x,y,w,h) in faces:
        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face,(100,100)).flatten().reshape(1,-1)

        feat = pca.transform(face)
        dists = np.linalg.norm(train_features - feat, axis=1)
        idx = np.argmin(dists)

        if dists[idx] < 3000:
            name = names[labels[idx]]
            now = datetime.now()
            pd.DataFrame([[name, now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S")]],
                         columns=["Name","Date","Time"]).to_csv(
                             "attendance.csv", mode="a", header=False, index=False)
        else:
            name = "Unknown"

        cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),2)
        cv2.putText(frame,name,(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.8,(255,0,0),2)

    cv2.imshow("Recognition", frame)
    if cv2.waitKey(1) == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
