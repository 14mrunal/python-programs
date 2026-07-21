
# Bulding in data sets availble already
import seaborn as sns
import matplotlib.pyplot as plt
data=sns.get_dataset_names()
print(data)

# load the dataset of penguins from this list
penguins=sns.load_dataset("penguins")
print(penguins)

# perform EDA on penguins Dataset
print(penguins.head())
print(penguins.tail())
print(penguins.shape)
print(penguins.size)
print(penguins.ndim)
print(penguins.info)

# display the graph of penguins dataset

# background color change 
sns.set_style("whitegrid")  # ticks,darkgrid,dark,white grid,white

# by using palette we can give cilor for this graph 
sns.set_palette("Set1") # Set1,Set2,Set3,muted,bright,pastel

# for design the graps
sns.set_context("paper")  # notebook,poster,talk,paper

sns.scatterplot(data=penguins,x="species",y="body_mass_g",hue="island",style="bill_length_mm")
plt.show()

# strip plot
sns.stripplot(data=penguins,x="species",y="body_mass_g",hue="island")
plt.show()

# swarm plot
sns.swarmplot(data=penguins,x="species",y="body_mass_g",hue="island")
plt.show()
