import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv("data/economic_index.csv")

sns.pairplot(data)
plt.show()