"""
#hierarchical clustring
#1) Agglomerative Clustering
from sklearn.cluster import AgglomerativeClustering
hours = [[1],[5],[2],[6],[9],[5],[7],[6],[3],[5],[2],[6]]
model=AgglomerativeClustering (n_clusters=2)
predict=model.fit_predict(hours)
print(hours)
print(predict)

from scipy.cluster.hierarchy import linkage,dendrogram
import matplotlib.pyplot as plt
linked=linkage(hours,method="ward")
dendrogram(linked)
plt.title("AgglomerativeClustering")
plt.show()


# 2) train the model by using Agglomerative Clustering

from sklearn.cluster import AgglomerativeClustering

marks = [[35], [90], [45], [70], [85], [90],[50],[45],[70]]
model=AgglomerativeClustering (n_clusters=2)
predict=model.fit_predict(marks)
print(marks)
print(predict)

from scipy.cluster.hierarchy import linkage,dendrogram
import matplotlib.pyplot as plt

linked=linkage(marks,method="ward")
dendrogram(linked)
plt.title("AgglomerativeClustering")
plt.show()

# 3) train the model by using Agglomerative Clustering
import pandas as pd
from sklearn.cluster import AgglomerativeClustering

# Dataset
data = {
    "Age": [1,2,4,6,10,13,15,17,22,25,30,35,42,48,55,62,68,72,80,90]
}

df = pd.DataFrame(data)

# Agglomerative Clustering
model = AgglomerativeClustering(n_clusters=4)
df["Cluster"] = model.fit_predict(df[["Age"]])

# Sort by Age
df = df.sort_values("Age")

# Cluster names
cluster_map = {
    3: "Baby",
    2: "Teenage",
    1: "Young",
    0: "Old"
}

df["Group"] = df["Cluster"].map(cluster_map)

print(df)

# 4) divisive approch
import pandas as pd
from sklearn.cluster import KMeans
data = {
    "Age": [1,2,4,6,10,13,15,17,22,25,30,35,42,48,55,62,68,72,80,90]
}
df = pd.DataFrame(data)

model= KMeans(n_clusters=2,random_state=42)
predict= model.fit_predict(df)
print(df)

# 5)
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
# Data
hours = np.array([[1],[5],[2],[6],[9],[5],[7],[6],[3],[5],[2],[6]])
df = pd.DataFrame(hours)

model= KMeans(n_clusters=2,random_state=42)
predict= model.fit_predict(df)
print(df)
"""
