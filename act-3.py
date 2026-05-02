import matplotlib.pyplot as plt
import seaborn as sns

marks=[20,50,40,30,70,10,100,94,55,73]
sns.histplot(marks, kde=True)
plt.title("ditribution of marks")
plt.xlabel("marks")
plt.ylabel("frequency")
plt.show()