
"""
# Bulding in data sets availble already
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
data=sns.get_dataset_names()
print(data)

# load the dataset of penguins from this list
penguins=sns.load_dataset("penguins")
print(penguins)

# histogram
sns.set_context("notebook")
sns.set_style("white")
sns.histplot(data = penguins,x="body_mass_g")
plt.show()

#
sns.histplot(data = penguins,x="body_mass_g",hue="species")
plt.show()

# 
sns.histplot(data = penguins,x="body_mass_g",hue="species",multiple="stack")
plt.show()

# regraction graph
sns.regplot(data= penguins,x="body_mass_g",y="flipper_length_mm",color="green" )
plt.show()

# line plot
sns.lineplot(data = penguins,x="body_mass_g",y="flipper_length_mm")

plt.show()

#
sns.set_style("whitegrid")
sns.lineplot(data = penguins,x="body_mass_g",y="flipper_length_mm",hue="species")
plt.show()

#
sns.set_style("whitegrid")
sns.lineplot(data = penguins,x="body_mass_g",y="flipper_length_mm",hue="species",style="island")
plt.show()

# joint plot
# kind function only support the kde,hist,scatter graph
# 1) kde
sns.jointplot(data = penguins,x="flipper_length_mm",y="body_mass_g",hue="species",kind="kde")
plt.show()

# 2) hist
sns.jointplot(data = penguins,x="flipper_length_mm",y="body_mass_g",hue="species",kind="hist")
plt.show()

# 3) scatter
sns.jointplot(data = penguins,x="flipper_length_mm",y="body_mass_g",hue="species",kind="scatter")
plt.show()

# bar plot

sns.barplot(data=penguins,x="species",y="body_mass_g",hue="island",palette="Set1")
plt.show()

sns.barplot(data=penguins,x="species",y="body_mass_g",hue="island",palette="Set1",estimator=np.median)
plt.show()


sns.barplot(data=penguins,x="species",y="body_mass_g",hue="island",palette="Set1",estimator=np.std)
plt.show()
"""

