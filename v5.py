from tkinter.font import names

from flask import Flask,request,jsonify
import hashlib
import pymysql
from dbutils.pooled_db import PooledDB

POOL=PooledDB(
    creator=pymysql,
    maxconnections=10,
    mincached=2,
    maxcached=3,
    blocking=True,
    setsession=[],
    ping=0,

    # settings.MYSQL_CONN_PARAMS
    host='localhost',
    port=3306,
    user='root',
    passwd='123456',
    charset="utf8mb4",
    db='flasklearning'

)

app=Flask(__name__)

def fetch_one(sql,params):
    conn=POOL.connection()
    cursor=conn.cursor()
    cursor.execute(sql,params)
    result=cursor.fetchone()
    cursor.close()
    conn.close() #将此链接交还连接池
    return result

@app.route("/bili",methods=["POST"])
def bili():

    "请求的url中需要带token /bili?token=______"
    # 1.token 是否为空
    token =request.args.get("token")
    if not token:
        return jsonify({"status": False,'else':"认证失败"})

    # 2. token 是否合法，连接MySQL执行命令

    # # 连接MySQL，自动执行 use userdb;
    # conn=pymysql.connect(host='localhost',port=3306,user='root',passwd='123456',charset="utf8mb4",db='flasklearning')
    # cursor=conn.cursor()
    #
    # cursor.execute("select * from user where token=%s",[token])
    # result = cursor.fetchone()
    # cursor.close()
    # conn.close()
    result=fetch_one("select * from user where token=%s",[token])

    if not result:
        return jsonify({"status": False,'else':"认证失败"})

    ordered_string=request.json.get("ordered_string")
    if not ordered_string:
        return jsonify({"status":False, 'error':"参数错误"})

    encyper_string=ordered_string+"50605060"
    obj=hashlib.md5(encyper_string.encode('utf-8'))
    sign=obj.hexdigest()
    return jsonify({"status":True,'data':sign})

if __name__=='__main__':
    app.run()
