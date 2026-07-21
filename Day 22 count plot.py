
# count plot
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data=sns.get_dataset_names()
print(data)

# load the dataset of penguins from this list
penguins=sns.load_dataset("penguins")
print(penguins)

# count plot
sns.countplot(data=penguins, x="species",hue="island")
plt.show()

# box plot
sns.boxplot(data=penguins, x="species",y="body_mass_g",hue="island")
plt.show()

# violin plot
sns.violinplot(data=penguins, x="species",y="body_mass_g",hue="island")
plt.show()

#
sns.violinplot(data=penguins, x="species",y="body_mass_g")
plt.show()

# violin plot by using swarm plot
sns.violinplot(data=penguins, x="species",y="body_mass_g",hue="island",palette="pastel")
sns.swarmplot(data=penguins, x="species",y="body_mass_g",hue="island",size=2)
plt.show()

# KDE Plot
sns.kdeplot(data=penguins, x="body_mass_g",hue="species",palette="pastel")
plt.show()

# kde plot 2
sns.kdeplot(data=penguins, x="body_mass_g",hue="species",palette="pastel",fill=True)
sns.despine()
plt.show()

# find corealation between coloms
columns=["bill_length_mm","flipper_length_mm","body_mass_g"]
corelation=penguins[columns].corr()
print(corelation)

# heatmap
sns.heatmap(data=penguins[columns].corr())
plt.show()

# heatmap 2
sns.heatmap(data=penguins[columns].corr(),annot=True,cmap="Blues")
plt.show()

# rug plot 1
sns.rugplot(data=penguins, x="body_mass_g",y="species",palette= "Set2")
plt.show()

# rug plot 2
sns.rugplot(data=penguins,y="body_mass_g",hue="species",palette= "Set2")
plt.show()

# rug plot 3
sns.rugplot(data=penguins,y="body_mass_g",hue="species",palette= "Set2",height=0.2)
plt.show()

# pair plot 2
sns.pairplot(data=penguins)
plt.show()

# pair plot 2
sns.pairplot(data=penguins,hue="species")
plt.show()

# kde pair plot
sns.pairplot(data= penguins,hue="species",palette= "Set2",diag_kind="hist")
plt.show()

# kde all pair plot
graph=sns.pairplot(data= penguins,hue="species",palette= "Set2")
graph.map_upper(sns.scatterplot)
graph.map_lower(sns.kdeplot)
graph.map_ding(sns.scatterplot)
graph.add_legend()
plt.show()













