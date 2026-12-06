import pandas as pd
import matplotlib
matplotlib.use("Agg")          
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []
for _ in range(n):
    label, sales = input().split()
    records.append([label, float(sales)])

df = pd.DataFrame(records, columns=["label", "sales"])
positions = list(range(len(df)))   

plt.figure(figsize=(8, 5))
plt.plot(positions, df["sales"], marker="o")
plt.xticks(positions, df["label"])
plt.title("Sales by Label (Line Chart)")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

plt.figure(figsize=(8, 5))
ax = sns.barplot(x=positions, y=df["sales"])
ax.set_xticks(positions)
ax.set_xticklabels(df["label"])
ax.set_title("Sales by Label (Bar Chart)")
ax.set_xlabel("Label")
ax.set_ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

total = df["sales"].sum()
top = df.loc[df["sales"].idxmax()]   

print("Total sales: {:.2f}".format(total))
print("Highest sales: {} ({:.2f})".format(top["label"], top["sales"]))