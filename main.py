from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import connection as conn_module

# create app object
app = FastAPI(title="2nd example", version="1.0.0")


# Schema for request body
class Product(BaseModel):
    name: str
    price: float | int


class ProductUpdate(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None
    price: Optional[float | int] = None


def get_db_connection():
    conn = getattr(conn_module, "connect", None)
    if conn is None or not conn.is_connected():
        raise HTTPException(
            status_code=500,
            detail={"error": "Database connection is not available"}
        )
    return conn


# create route/path
# http://127.0.0.1:8000
@app.get("/")
def home():
    return JSONResponse(content={"home": "api has been started successfully"})


# http://127.0.0.1:8000/product
@app.get("/product")
def product():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        sql = "SELECT id, name, price FROM product_2 ORDER BY id ASC"
        cursor.execute(sql)
        result = cursor.fetchall()
        return JSONResponse(content=result)
    finally:
        cursor.close()


# POST using JSON body or query params:
# http://127.0.0.1:8000/product?name=aaa&price=999
@app.post("/product")
def add(
    product: Optional[Product] = None,
    name: Optional[str] = None,
    price: Optional[float | int] = None
):
    prod_name = product.name if product else name
    prod_price = product.price if product else price

    if not prod_name or prod_price is None:
        return JSONResponse(
            status_code=400,
            content={
                "error": "Missing required fields: 'name' and 'price' must be provided in JSON body or as query parameters"
            }
        )

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        sql = "INSERT INTO product_2 (name, price) VALUES (%s, %s)"
        values = (prod_name, prod_price)
        cursor.execute(sql, values)
        conn.commit()
        new_id = cursor.lastrowid

        new_product = {"id": new_id, "name": prod_name, "price": prod_price}
        return JSONResponse(
            status_code=201,
            content={"message": "Product added successfully", "product": new_product}
        )
    finally:
        cursor.close()


# PUT using JSON body or query params:
# http://127.0.0.1:8000/product?id=1&name=aaa&price=999
@app.put("/product")
def update(
    product: Optional[ProductUpdate] = None,
    name: Optional[str] = None,
    price: Optional[float | int] = None,
    id: Optional[int] = None
):
    prod_id = product.id if product else id
    prod_name = product.name if product else name
    prod_price = product.price if product else price

    if prod_name is None or prod_price is None or prod_id is None:
        return JSONResponse(
            status_code=400,
            content={
                "error": "Missing required fields: 'name' and 'price' and 'id' must be provided in JSON body or as query parameters"
            }
        )

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        sql = "UPDATE product_2 SET name = %s, price = %s WHERE id = %s"
        values = (prod_name, prod_price, prod_id)
        cursor.execute(sql, values)
        conn.commit()

        if cursor.rowcount != 0:
            updated_product = {"id": prod_id, "name": prod_name, "price": prod_price}
            return JSONResponse(
                content={"message": "Product updated successfully", "product": updated_product}
            )
        return JSONResponse(
            status_code=404,
            content={"message": "Product not found"}
        )
    finally:
        cursor.close()


# DELETE using query param:
# http://127.0.0.1:8000/product?id=1
@app.delete("/product")
def delete(id: Optional[int] = None):
    if id is None:
        return JSONResponse(
            status_code=400,
            content={"error": "Missing required fields: 'id' must be provided as query parameter"}
        )

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        sql = "DELETE FROM product_2 WHERE id = %s"
        cursor.execute(sql, (id,))
        conn.commit()

        if cursor.rowcount != 0:
            return JSONResponse(content={"message": "Product deleted successfully"})
        return JSONResponse(
            status_code=404,
            content={"message": "Product not found"}
        )
    finally:
        cursor.close()


# to run the command
# fastapi dev 2_methods.py
# or
# fastapi run 2_methods.py