"""
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt
x=[[1],[2],[3],[4],[5]]
y=[0,0,1,1,1]

model=LogisticRegression()
model.fit(x,y)
result=model.predict([[2]])
result=model.predict([[3]])
result=model.predict([[5]])
print(result)

from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt
x=[[30],[35],[40],[50],[65]]
y=[0,0,1,1,1]

model=LogisticRegression()
model.fit(x,y)
result=model.predict([[50]])
result=model.predict([[60]])
result=model.predict([[65]])
print(result)
"""





