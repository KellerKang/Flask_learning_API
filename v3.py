from tkinter.font import names

from flask import Flask,request,jsonify
import hashlib
app=Flask(__name__)

def get_user_dict():
    info_dict={}
    with open("db.txt",mode='r',encoding='utf-8') as f:
        for line in f:
            line=line.strip()
            token,name=line.split(",")
            info_dict[token]=name
    return info_dict

@app.route("/bili",methods=["POST"])
def bili():

    "请求的url中需要带token /bili?token=______"

    token =request.args.get("token")
    if not token:
        return jsonify({"status": False,'else':"认证失败"})

    user_dict =get_user_dict()
    if token not in user_dict:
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
