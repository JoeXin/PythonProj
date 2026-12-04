import logging
from datetime import date
from pathlib import Path

import pandas as pd
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

BASE = Path(__file__).parent
logging.basicConfig(
    filename=BASE / "report.log",
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    encoding="utf-8",
)

def main():
    df = pd.read_csv(BASE / "expenses.csv")
    df = df.drop_duplicates()
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df = df.dropna(subset=["amount"])

    by_category = df.groupby("category")["amount"].sum().sort_values(ascending=False).reset_index()
    by_payer = df.groupby("payer")["amount"].sum().sort_values(ascending=False).reset_index()

    out_dir = BASE / "reports"
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / f"费用报表-{date.today()}.xlsx"

    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="明细", index=False)
        by_category.to_excel(writer, sheet_name="分类汇总", index=False)
        by_payer.to_excel(writer, sheet_name="付款人汇总", index=False)
        wb = writer.book
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill("solid", fgColor="4472C4")
        for ws in wb.worksheets:
            for cell in ws[1]:
                cell.font = header_font
                cell.fill = header_fill
            for col in ws.columns:
                max_len = max(len(str(c.value)) for c in col if c.value is not None)
                ws.column_dimensions[get_column_letter(col[0].column)].width = max_len + 4
            ws.freeze_panes = "A2"

    logging.info(f"报表已生成：{out_path.name}，共 {len(df)} 行，总支出 {df['amount'].sum():.2f}")
    print(f"done: {out_path}")

if __name__ == "__main__":
    main()