import pandas as pd

# 先造一份脏数据（真实数据的常见问题都在这）
dirty = """id,title,amount,category,payer,date
1,午饭,35.5,餐饮,张三,2026-12-01
2,打车,"¥1,200",交通,李四,2026/12/02
3,咖啡,,餐饮,张三,2026-12-03
4,打印纸,45, 办公 ,王五,2026-12-03
4,打印纸,45, 办公 ,王五,2026-12-03
5,晚饭,88,餐饮,,2026-12-04
6,地铁卡,50,交通,张三,日期坏了
"""
with open("dirty_expenses.csv", "w", encoding="utf-8") as f:
    f.write(dirty)

df = pd.read_csv("dirty_expenses.csv")
print("原始形状：", df.shape)
print("每列缺失数：")
print(df.isna().sum())

# 1. 去重复行
df = df.drop_duplicates()

# 2. 金额清洗：去空格、去 ¥ 和千分位逗号，转数字（转不了的变 NaN）
df["amount"] = (
    df["amount"].astype(str).str.strip()
    .str.replace("¥", "", regex=False)
    .str.replace(",", "", regex=False)
)
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# 3. 文本列去首尾空格
for col in ["title", "category", "payer"]:
    df[col] = df[col].str.strip()

# 4. 日期解析（坏日期变 NaT）
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# 5. 缺失处理：金额缺失删行，分类/付款人缺失填"未知"
df = df.dropna(subset=["amount"])
df["category"] = df["category"].fillna("未知")
df["payer"] = df["payer"].fillna("未知")

print("\n清洗后形状：", df.shape)
print(df)
print("总支出：", df["amount"].sum())

df.to_csv("clean_expenses.csv", index=False)
print("已写出 clean_expenses.csv")