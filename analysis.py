import pandas as pd
data=pd.read_csv("students1.csv")
#print(data)
print(data.columns)
data.columns=data.columns.str.strip()
subjects=['Math','Science','English']
print(data[subjects].mean())
data["TotalMarks"]=data["Math"]+data["Science"]+data["English"]
print(data)
import matplotlib.pyplot as plt
plt.scatter(data["StudyHours"],data["TotalMarks"])
plt.xlabel("Study Hours")
plt.ylabel("Total marks")
plt.title("study hours vs marks")
plt.show()
data[["Math","Science","English"]].mean().plot(kind="bar")
plt.title("Average marks per subject")
plt.ylabel("Marks")
plt.show()