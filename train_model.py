from pathlib import Path
import joblib
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

X, y = load_iris(return_X_y=True)

clf = LogisticRegression(max_iter=200)
clf.fit(X, y)

Path("models").mkdir(exist_ok=True)
joblib.dump(clf, "models/iris.joblib")
print("Saved models/iris.joblib")