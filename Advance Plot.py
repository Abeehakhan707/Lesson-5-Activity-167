import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

sns.set(style='darkgrid')

iris = pd.read_csv('Iris Dataset.csv')

print(iris.head())
print(iris.columns)

sns.barplot(x="Species", y="SepalLengthCm", data=iris)
plt.show()

sns.countplot(x="Species", data=iris)
plt.show()

sns.boxplot(x="Species", y="SepalWidthCm", data=iris)
plt.show()

sns.swarmplot(x="Species", y="SepalWidthCm", data=iris)
plt.show()


sns.displot(iris["SepalWidthCm"])
plt.show()

plt.show()

sns.pairplot(
    iris,
    vars=["SepalLengthCm", "SepalWidthCm",
          "PetalLengthCm", "PetalWidthCm"],
    hue="Species"
)
plt.show()