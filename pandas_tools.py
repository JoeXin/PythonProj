import pandas as pd

df = pd.read_csv("expenses.csv")

print(df.head())    # 前 5 行
print(df.shape)     # (行数, 列数)
print(df.dtypes)    # 每列类型

# 筛选：餐饮且金额 > 30
big_food = df[(df["category"] == "餐饮") & (df["amount"] > 30)]
print(big_food)

# 分组汇总
by_category = df.groupby("category")["amount"].sum().sort_values(ascending=False)
by_payer = df.groupby("payer")["amount"].sum().sort_values(ascending=False)
print(by_category)
print(by_payer)
print("总支出：", df["amount"].sum())

# 写出结果
by_category.to_csv("summary_pandas.csv", header=["金额"])
by_category.to_excel("summary_pandas.xlsx", header=["金额"])
print("已写出 summary_pandas.csv / .xlsx")