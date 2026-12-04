# import os
# import uuid
#
# #
# #
# # print('We are the {} who say "{}!"'.format('knights', 'Ni'))
# #
# # print("hello  python!")
# #
# # class ClassA():
# #     var1 = '两点水'
# #
# #     @classmethod
# #     def fun1(cls, age):  # 定义了个 age 参数
# #         print('我是 fun1' + cls.var1)
# #         print('年龄： ' + str(age))
# #
# #
# # ClassA.fun1(18)  # 多了个参数
# #
# #
# # def fib(n):
# #
# #     a,b = 0,1
# #     while a < n:
# #         print(a, end=' ')
# #         a,b = b,a+b
# #     print()
# #
# # def fib2(n):
# #     result = []
# #     a,b = 0,1
# #     while a < n:
# #         result.append(a)
# #         a,b = b,a+b
# #     return result
# #
# # fib(100)
# # print(fib2(100))
# #
# #
# # def scope_test():
# #     def do_local():
# #         spam = "local spam"
# #
# #     def do_nonlocal():
# #         nonlocal spam
# #         spam = "nonlocal spam"
# #
# #     def do_global():
# #         global spam
# #         spam = "global spam"
# #
# #     spam = "test spam"
# #     do_local()
# #     print("After local assignment:", spam)
# #     do_nonlocal()
# #     print("After nonlocal assignment:", spam)
# #     do_global()
# #     print("After global assignment:", spam)
# #
# # scope_test()
# # print("In global scope:", spam)
# #
# #
# # class MyClass:
# #     i=12456
# #
# #     def f(self):
# #         return 'hello world'
# #
# # x=MyClass()
# #
# # print(x.f())
# #
# #
# import jwt
# import pymysql
# from fastapi import FastAPI,Query,HTTPException,Request,Depends,Header
# from fastapi.exceptions import RequestValidationError
# from pydantic import BaseModel,Field
# from pymysql.cursors import DictCursor
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.responses import JSONResponse
# from starlette.exceptions import HTTPException as StarletteHTTPException
# from datetime import datetime ,timedelta,timezone
#
#
# SECRET_KEY = 'abcdefghi'
#
# class LoginIn(BaseModel):
#     username: str
#     password: str
#
# app = FastAPI()
#
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )
#
#
# @app.exception_handler(StarletteHTTPException)
# async def http_exception_handler(request: Request, exc: StarletteHTTPException):
#     return JSONResponse(
#         status_code=exc.status_code,
#         content={
#             "success": "false",
#             "code": str(exc.status_code),
#             "result": "null",
#             "error": exc.detail,
#             "msg": "接口调用失败",
#         },
#     )
#
#
# @app.exception_handler(RequestValidationError)
# async def validation_exception_handler(request: Request, exc: RequestValidationError):
#     return JSONResponse(
#         status_code=422,
#         content={
#             "success": "false",
#             "code": "422",
#             "result": "null",
#             "error": str(exc),
#             "msg":"参数校验失败"
#         }
#     )
#
# def get_conn():
#     return pymysql.connect(
#         host="localhost",
#         port=3306,
#         user="root",
#         password="Q1w2e3r4!",
#         database="fastapi_learn",
#         charset="utf8mb4"
#     )
#
# def init_db():
#     conn = get_conn()
#     with conn.cursor() as cur:
#         cur.execute("""
#                     CREATE TABLE IF NOT EXISTS expenses
#                     (
#                         id
#                         VARCHAR
#                     (
#                         36
#                     ) PRIMARY KEY,
#                         title VARCHAR
#                     (
#                         50
#                     ) NOT NULL,
#                         amount DECIMAL
#                     (
#                         10,
#                         2
#                     ) NOT NULL,
#                         category VARCHAR
#                     (
#                         20
#                     ) NOT NULL DEFAULT '其他',
#                         payer VARCHAR
#                     (
#                         20
#                     ) NOT NULL,
#                         note VARCHAR
#                     (
#                         200
#                     )
#                         ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
#                     """)
#         conn.commit()
#         conn.close()
#
# init_db()
#
# class ExpenseIn(BaseModel):
#     title:str=Field(min_length=1,max_length=50)
#     amount:float=Field(ge=0)
#     category:str="其他"
#     payer:str=Field(min_length=1)
#     note:str| None=None
#
# class ExpenseOut(BaseModel):
#     id:int
#
# @app.post('/login')
# def login(body: LoginIn):
#     if body.username!='admin' and body.password!='123456':
#         raise  HTTPException(status_code=401,detail='账号密码错误')
#     payload={
#         'username':body.username,
#         'exp':datetime.now(timezone.utc)+timedelta(hours=2),
#     }
#     token=jwt.encode(
#         payload,
#         SECRET_KEY,
#         algorithm='HS256'
#     )
#     return {
#         "access_token":token,
#         "token_type":"bearer",
#     }
#
#
# def get_current_user(
#         authorization:str | None=Header(default=None)
# ):
#     if not authorization or not authorization.startswith('Bearer '):
#         raise  HTTPException(status_code=401,detail='未登录')
#     token=authorization[7:]
#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
#     except jwt.PyJWKError:
#         raise HTTPException(status_code=401,detail='token无效')
#     return payload['username']
#
#
# @app.get("/")
# def root():
#     return {
#     "success": "true",
#     "code": "null",
#     "result": [
#
#     ],
#     "error": "null",
#     "msg": "接口调用成功"
# }
#
# @app.get("/items/{item_id}")
# def read_item(item_id: int, q: str = None):
#     conn = get_conn()
#     with conn.cursor() as cur:
#          cur.execute("SELECT * FROM expenses WHERE id = %s", (item_id,))
#          row = cur.fetchone()
#     conn.close()
#     if row is None:
#         raise HTTPException(status_code=404, detail="Item not found")
#     return row
#
# @app.post("/expenses", status_code=201,)
# def create_expense(body: ExpenseIn,user:str=Depends(get_current_user)):
#     expense_id = str(uuid.uuid4())
#     conn = get_conn()
#     with conn.cursor() as cur:
#         cur.execute(
#             "INSERT INTO expenses (id, title, amount, category, payer, note) VALUES (%s, %s, %s, %s, %s, %s)",
#             (expense_id, body.title, body.amount, body.category, body.payer, body.note),
#         )
#     conn.commit()
#     conn.close()
#     return {
#         "success": "true",
#         "code": "null",
#         "result": {"id": expense_id, **body.model_dump()},
#         "error": "null",
#         "msg": "接口调用成功",
#     }
#
# @app.get("/expenses")
# def list_expenses(
#     category: str | None = None,
#     limit: int = Query(default=20, ge=1, le=100),
# ):
#     sql = "SELECT * FROM expenses"
#     params = []
#     if category:
#         sql += " WHERE category = %s"
#         params.append(category)
#     sql += " LIMIT %s"
#     params.append(limit)
#     conn = get_conn()
#     with conn.cursor() as cur:
#         cur.execute(sql, params)
#         rows = cur.fetchall()
#     conn.close()
#     return rows
#
#
# @app.post("/expenses", response_model=ExpenseOut, status_code=201)
# def create_expense(body: ExpenseIn):
#     return  {
#         "id": str(uuid.uuid4()),
#         **body.model_dump(),
#         # "success": "true",
#         # "code": "null",
#         # "result": {
#         #     'id': str(uuid.uuid4()),
#         #     **body.model_dump()
#         # },
#         # "error": "null",
#         # "msg": "接口调用成功"
#     }
#
#
# @app.delete("/expenses/{expense_id}")
# def delete_expense(expense_id: str, user: str = Depends(get_current_user)):
#     conn = get_conn()
#     with conn.cursor() as cur:
#         cur.execute("DELETE FROM expenses WHERE id = %s", (expense_id,))
#         deleted = cur.rowcount
#     conn.commit()
#     conn.close()
#     if deleted == 0:
#         raise HTTPException(status_code=404, detail="费用不存在")
#     return {"deleted": expense_id, "by": user}
#
# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="127.0.0.1", port=8080)
#
#
#
#
#
#
#
#
#
#
#

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.database import init_db
from app.routers import auth, expenses

app = FastAPI(title="费用记账 API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()

@app.get("/")
def root():
    return {"message": "hello"}

@app.exception_handler(StarletteHTTPException)
async def http_error_handler(request: Request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": "false",
            "code": str(exc.status_code),
            "result": "null",
            "error": exc.detail,
            "msg": "接口调用失败",
        },
    )

@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "success": "false",
            "code": "422",
            "result": "null",
            "error": str(exc.errors()),
            "msg": "参数校验失败",
        },
    )

app.include_router(auth.router)
app.include_router(expenses.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)
