import pandas as pd
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

df = pd.read_csv("expenses.csv")
by_category = df.groupby("category")["amount"].sum().sort_values(ascending=False).reset_index()
by_payer = df.groupby("payer")["amount"].sum().sort_values(ascending=False).reset_index()

with pd.ExcelWriter("费用报表.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="明细", index=False)
    by_category.to_excel(writer, sheet_name="分类汇总", index=False)
    by_payer.to_excel(writer, sheet_name="付款人汇总", index=False)

    wb = writer.book
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill("solid", fgColor="4472C4")

    for ws in wb.worksheets:
        # 表头加粗 + 蓝底白字
        for cell in ws[1]:
            cell.font = header_font
            cell.fill = header_fill
        # 列宽按最长内容估算
        for col in ws.columns:
            max_len = max(len(str(c.value)) for c in col if c.value is not None)
            ws.column_dimensions[get_column_letter(col[0].column)].width = max_len + 4
        ws.freeze_panes = "A2"   # 冻结表头

    # 明细表金额列（第 3 列）千分位格式
    ws = wb["明细"]
    for cell in ws["C"][1:]:
        cell.number_format = '#,##0.00'

print("已生成 费用报表.xlsx")