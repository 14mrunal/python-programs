
from sklearn.svm import SVC
X = [
    [180, 7],
    [200, 7.5],
    [250, 8],
    [300, 8.5],
    [330, 9],
    [360, 9.5]
]

y = ["Apple", "Apple", "Apple", "Orange", "Orange", "Orange"]

model=SVC(kernel="linear")
model.fit(X,y)
weight=input("enter weight:")
size=input("enter size:")
predication=model.predict([[weight,size]])
print(predication)


# House Price prediction (suppert vector for regection)
X = [
    [800],
    [1000],
    [1200],
    [1500],
    [1800],
    [2000]
]


y = [30, 38, 45, 58, 70, 80]

model=SVC(kernel="linear")
model.fit(X,y)
weight=input("enter weight:")

predication=model.predict([[weight]])
print(predication)

# model evaluation
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from math import sqrt

y_pred = model.predict(X)

mae = mean_absolute_error(y, y_pred)
print(mae)

mse = mean_squared_error(y, y_pred)
print(mse)

rmse = sqrt(mse)
print(rmse)

r2 = r2_score(y, y_pred)
print(r2)  


# Model fitting

from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score,f1_score
# Training Data
X = [[1], [2], [3], [4]]
y = [0, 0, 1, 1]

model = SVC(kernel="linear")
model.fit(X, y)
y_pred = model.predict(X)


accuracy = accuracy_score(y, y_pred)
precision = precision_score(y, y_pred)
recall = recall_score(y, y_pred)
f1=f1_score(y,y_pred)
cm = confusion_matrix(y, y_pred)


print("Predicted Values :", y_pred)
print("Accuracy :", accuracy)
print("Precision :", precision)
print("Recall :", recall)
print("f1 score:",f1)
print("Confusion Matrix :")
print(cm)
