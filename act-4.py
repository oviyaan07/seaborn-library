import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data= {
    "math":[80,70,95],
    "science":[90,60,80],
    "english":[70,85,60]
}

df=pd.DataFrame(data,index=["reauhl",'raj','ram'])
print(df)
sns.heatmap(df,annot=True)
plt.show()