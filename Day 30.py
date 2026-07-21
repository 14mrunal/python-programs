

# k-means clustring algorithm (unsupervised ML)
from sklearn.cluster import KMeans
students = [
    [1 , 20],
    [2 , 42],
    [3 , 45],
    [4 , 90],
    [5 , 88],
    [6 , 90],
    [7 , 45]
    ]
model=KMeans(n_clusters=2)
groups=model.fit_predict(students)
print("data:",students)
print("cluster:",groups)


#

from sklearn.cluster import KMeans
students = [
    [40,45],
    [42,43],
    [45,50],
    [85,90],
    [88,92],
    [90,95],
    [45,40]
    ]

  #maths and science

model=KMeans(n_clusters=3)
groups=model.fit_predict(students)
print("data:",students)
print("cluster:",groups)


#

import matplotlib.pyplot as plt
x=[] #math 
y=[] # sci

for i in students:
    x.append(students[0])
    y.append(students[1])
print(x)
print(y)

plt.scatter(x,y)
centers=model.cluster_centers_
plt.scatter(centers[:,0],centers[:,0],marker="*")
plt.show()

#elbo method

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
data={
    "Income": [20,25,30,35,40,50,55,60,65,70],
    "Spending": [15,18,22,28,35,55,60,70,75,85]
}
df=pd.DataFrame(data)

X=df[["Income","Spending"]]

WCSS= []

for i in range(1,11):
    model= KMeans(n_clusters=i, random_state=42)
    model.fit(X)
    WCSS.append(model.inertia_)

plt.plot(range(1,11),WCSS,marker="o")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.title("Elbow Method")
plt.grid()
plt.show()


# model train
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

data = {
    "Income": [20,25,30,35,40,50,55,60,65,70],
    "Spending": [15,18,22,28,35,55,60,70,75,85]
}

df = pd.DataFrame(data)


X = df[["Income", "Spending"]]

model = KMeans(n_clusters=2, random_state=42)
model.fit(X)


df["Cluster"] = model.predict(X)

print(df)


print("\nCluster Centers:")
print(model.cluster_centers_)

plt.scatter(df["Income"], df["Spending"],
            c=df["Cluster"], cmap="viridis", s=100)


plt.scatter(model.cluster_centers_[:,0],
            model.cluster_centers_[:,1],
            color="red", marker="X", s=250,
            label="Centroids")

plt.xlabel("Income")
plt.ylabel("Spending")
plt.title("K-Means Clustering (k=2)")
plt.legend()
plt.grid()
plt.show()


# Que 4)
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Given Data
X = np.array([
    [5000, 2],   # low spender
    [4500, 3],
    [20000, 15], # high spender
    [18000, 12],
    [10000, 8],  # medium
    [9500, 7],
])

# Apply KMeans
model = KMeans(n_clusters=3)
labels = model.fit_predict(X)

# Print output
print("Data:\n", X)
print("Clusters:", labels)

# Plot points
plt.scatter(X[:,0], X[:,1], c=labels)

# Plot centers
centers = model.cluster_centers_
plt.scatter(centers[:,0], centers[:,1], marker='x', s=200)

# Labels
plt.xlabel("Spending Amount")
plt.ylabel("Visit Frequency")

plt.show()




