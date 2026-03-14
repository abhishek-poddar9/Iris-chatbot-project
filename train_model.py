from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pandas as pd
import pickle


iris = load_iris()


df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["target"] = iris.target


X = df[iris.feature_names]
y = df["target"]


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)


with open("iris_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model trained successfully and saved as iris_model.pkl")