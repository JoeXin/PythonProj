import csv
from collections import defaultdict
from pathlib import Path

csv_path=Path.cwd() / 'expenses.csv'
#
# if not csv_path.exists():
#     rows = [
#         ["id", "title", "amount", "category", "payer", "note"],
#         ["1", "午饭", "35.5", "餐饮", "张三", ""],
#         ["2", "打车", "20", "交通", "李四", "去机场"],
#         ["3", "咖啡", "18", "餐饮", "张三", ""],
#         ["4", "打印纸", "45", "办公", "王五", ""],
#         ["5", "晚饭", "88", "餐饮", "李四", "聚餐"],
#         ["6", "地铁卡充值", "50", "交通", "张三", ""],
#     ]
#     with open(csv_path, "w", newline="", encoding="utf-8") as f:
#         csv.writer(f).writerows(rows)
#     print("已生成示例 expenses.csv")


# 读数据并汇总
by_category = defaultdict(float)
by_payer = defaultdict(float)
total = 0.0

with open(csv_path, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        amount = float(row["amount"])   # CSV 读出来的都是字符串，要自己转数字
        by_category[row["category"]] += amount
        by_payer[row["payer"]] += amount
        total += amount

print(f"总支出：{total:.2f}")
print("按分类：")
for k, v in sorted(by_category.items(), key=lambda x: -x[1]):
    print(f"  {k}: {v:.2f}")
print("按付款人：")
for k, v in sorted(by_payer.items(), key=lambda x: -x[1]):
    print(f"  {k}: {v:.2f}")

# 把汇总写回一个新 CSV
out_path = Path.cwd() / "summary.csv"
with open(out_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["维度", "名称", "金额"])
    for k, v in by_category.items():
        writer.writerow(["分类", k, f"{v:.2f}"])
    for k, v in by_payer.items():
        writer.writerow(["付款人", k, f"{v:.2f}"])
print(f"汇总已写入 {out_path.name}")