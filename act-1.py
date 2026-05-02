import seaborn as sns
import matplotlib.pyplot as plt

fruits=["mango", "apple", 'banana', 'grapes', 'orange']
numbers=[30,10,25,20,15]
sns.barplot(x=fruits,y=numbers)
plt.show()