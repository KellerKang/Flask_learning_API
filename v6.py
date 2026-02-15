from tkinter.font import names
from flask import Flask,request,jsonify
import hashlib
import pymysql
from dbutils.pooled_db import PooledDB
import uuid
import redis
import json

app=Flask(__name__)

REDIS_POOL=redis.ConnectionPool(host='127.0.0.1',password='',port=6379,encoding='utf-8',max_connections=100)
TASK_QUEUE="spider_task_list"
RESULT_QUEUE="spider_result_dict"

@app.route("/task",methods=["POST"])
def task():

    ordered_string=request.json.get("ordered_string")
    if not ordered_string:
        return jsonify({"status":False, 'error':"参数错误"})

    # 1.生成任务ID
    tid=str(uuid.uuid4())
    # 2.放入redis队列
    task_dict={'tid':tid,'data':ordered_string}
    # REDIS_CONN_PARAMS={
    #     "host":'127.0.0.1',
    #     "password":'',
    #     "port":6379,
    #     "encoding":'utf-8'
    # }
    conn=redis.Redis(connection_pool=REDIS_POOL)
    conn.lpush(TASK_QUEUE,json.dumps(task_dict))

    # 3.返回给用户
    return jsonify({"status": True, 'data': tid,'message':"正在处理中，预计1分钟完成"})

@app.route("/result",methods=["GET"])
def result():
    tid=request.args.get("tid")
    if not tid:
        return jsonify({"status":False,'error':"参数错误"})
    # REDIS_CONN_PARAMS = {
    #     "host": '127.0.0.1',
    #     "password": '',
    #     "port": 6379,
    #     "encoding": 'utf-8'
    # }
    conn = redis.Redis(connection_pool=REDIS_POOL)
    sign=conn.hget(RESULT_QUEUE,tid)
    if not sign:
        return jsonify({"status":True,'data':"","message":"Undone， please wait"})

    sign_string=sign.decode('utf-8')
    conn.hdel(RESULT_QUEUE,tid)

    return jsonify({"status":True,'data':sign_string})


if __name__=='__main__':
    app.run()


