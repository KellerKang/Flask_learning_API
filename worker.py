#去队列中获取任务，执行并写入到结果队列
import redis
import json
import hashlib

from redis_test_code import REDIS_CONN_PARAMS
REDIS_POOL=redis.ConnectionPool(host='127.0.0.1',password='',port=6379,encoding='utf-8',max_connections=100)
TASK_QUEUE="spider_task_list"
RESULT_QUEUE="spider_result_dict"

def get_task():
    conn=redis.Redis(connection_pool=REDIS_POOL)
    data=conn.brpop(TASK_QUEUE,timeout=10)
    if not data:
        return
    return json.loads(data[1].decode('utf-8'))

def set_result(tid,value):
    conn=redis.Redis(connection_pool=REDIS_POOL)
    conn.hset(RESULT_QUEUE,tid,value)

def run():
    while True:
        """1.redis中获取任务"""
        task_dict=get_task()
        print(task_dict)
        if not task_dict:
            continue

        """2.执行耗时操作"""
        ordered_string=task_dict['data']
        encyper_string = ordered_string + "50605060"
        obj = hashlib.md5(encyper_string.encode('utf-8'))
        sign = obj.hexdigest()

        """3.写入到结果队列"""
        tid=task_dict['tid']
        set_result(tid,sign)

if __name__=='__main__':
    run()