import uuid

from fastapi import APIRouter, Depends, HTTPException, Query

from app.database import get_conn
from app.deps import get_current_user
from app.schemas import ExpenseIn

router = APIRouter(prefix="/expenses", tags=["费用"])

@router.post("", status_code=201)
def create_expense(body: ExpenseIn, user: str = Depends(get_current_user)):
    expense_id = str(uuid.uuid4())
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute(
            "INSERT INTO expenses (id, title, amount, category, payer, note) VALUES (%s, %s, %s, %s, %s, %s)",
            (expense_id, body.title, body.amount, body.category, body.payer, body.note),
        )
    conn.commit()
    conn.close()
    return {
        "success": "true",
        "code": "null",
        "result": {"id": expense_id, **body.model_dump()},
        "error": "null",
        "msg": "接口调用成功",
    }

@router.get("")
def list_expenses(
    category: str | None = None,
    limit: int = Query(default=20, ge=1, le=100),
):
    sql = "SELECT * FROM expenses"
    params = []
    if category:
        sql += " WHERE category = %s"
        params.append(category)
    sql += " LIMIT %s"
    params.append(limit)
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute(sql, params)
        rows = cur.fetchall()
    conn.close()
    return rows

@router.get("/{expense_id}")
def get_expense(expense_id: str):
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM expenses WHERE id = %s", (expense_id,))
        row = cur.fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="费用不存在")
    return row

@router.delete("/{expense_id}")
def delete_expense(expense_id: str, user: str = Depends(get_current_user)):
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("DELETE FROM expenses WHERE id = %s", (expense_id,))
        deleted = cur.rowcount
    conn.commit()
    conn.close()
    if deleted == 0:
        raise HTTPException(status_code=404, detail="费用不存在")
    return {"deleted": expense_id, "by": user}