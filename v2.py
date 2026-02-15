from flask import Flask,request,jsonify
import hashlib
app=Flask(__name__)

@app.route("/bili",methods=["POST"])
def bili():
    ordered_string=request.json.get("ordered_string")
    if not ordered_string:
        return jsonify({"status":False, 'error':"参数错误"})

    encyper_string=ordered_string+"50605060"
    obj=hashlib.md5(encyper_string.encode('utf-8'))
    sign=obj.hexdigest()
    return jsonify({"status":True,'data':sign})

if __name__=='__main__':
    app.run()
