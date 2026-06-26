
import os, cv2, joblib, numpy as np
from sklearn.decomposition import PCA

X, labels = [], []
label_names = []

dataset = "dataset"
for idx, person in enumerate(os.listdir(dataset)):
    person_path = os.path.join(dataset, person)
    if not os.path.isdir(person_path):
        continue
    label_names.append(person)
    for img_name in os.listdir(person_path):
        img = cv2.imread(os.path.join(person_path, img_name), cv2.IMREAD_GRAYSCALE)
        if img is None:
            continue
        img = cv2.resize(img, (100,100))
        X.append(img.flatten())
        labels.append(idx)

X = np.array(X)
pca = PCA(n_components=min(20, len(X)))
features = pca.fit_transform(X)

joblib.dump(pca, "model/pca_model.pkl")
joblib.dump(features, "model/features.pkl")
joblib.dump(labels, "model/labels.pkl")
joblib.dump(label_names, "model/names.pkl")

print("Training complete.")
