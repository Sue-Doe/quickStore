from dotenv import load_dotenv
import os
import pymysql
import json

load_dotenv("cred.env")


class DatabaseManager:
    
    def __init__(self):
        pass
    
    def getConnection(self):
        conn = pymysql.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        return conn
    
    def getAllUsers(self):
        with self.getConnection().cursor() as cur:
            cur.execute("SELECT * FROM USERS")
            print(cur.fetchall())
        
    def getProducts(self):
        with self.getConnection().cursor() as cur:
            products = []
            cur.execute("SELECT ID, NAME, PATH, PRICE FROM PRODUCTS")
            for prod in cur.fetchall():
                data = {
                    "product_id": prod[0],
                    "product_name": prod[1],
                    "product_path": prod[2],
                    "product_price": prod[3]
                }
                products.append(data)
            return json.dumps(products)
        
    def getProduct(self, id):
        with self.getConnection().cursor() as cur:
            cur.execute(f"SELECT ID, NAME, PATH, PRICE FROM PRODUCTS WHERE ID = {id}")
            prod = cur.fetchone()
            data = {
                "product_id": prod[0],
                "product_name": prod[1],
                "product_path": prod[2],
                "product_price": prod[3]
            }
            return data