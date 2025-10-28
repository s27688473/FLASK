from flask import Flask
from flask import request  #獲取用戶登入訊息
from flask import redirect  #將用戶導向另一個網址
from flask import render_template  #樣板引擎
from flask import session  #使用者狀態管理
import json
import pymongo  #載入mongodb模組
from bson.objectid import ObjectId

app=Flask(
    __name__,  #建立Application物件
    static_folder="static",  #靜態檔案的資料夾名稱
    static_url_path="/"  #靜態檔案對應的網址路徑:http://127.0.0.1:4000/檔案名稱
)
app.secret_key="123" #密鑰可以是任何字串，但不能讓其他人知道

#連線到MongoDB雲端資料庫
client=pymongo.MongoClient("mongodb+srv://s27688473:gosick0210@cluster0.qyhrg4b.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
#選擇操作member_system資料庫
db=client.member_system
collection=db.users  #選擇操作users集合
print("資料庫連線建立成功")


@app.route("/")
def home():
    return render_template("singin.html")

@app.route("/templates")
def templates():
    return render_template("templates.html")

@app.route("/singup",methods=["POST"])
def singup():
    email=request.form["email"]
    password=request.form["password"]
    nickname=request.form["nickname"]
    result=collection.find_one({
        "帳號(email)":email
    })
    if result != None:
        return redirect("/error?msg=信箱已經被註冊")
    collection.insert_one({
    "暱稱":nickname,
    "帳號(email)":email,
    "密碼":password
    })
    return redirect("/welcome")

@app.route("/singin",methods=["POST"])
def singin():
    email=request.form["email"]
    password=request.form["password"]
    result=collection.find_one({
        "$and":[
            {"帳號(email)":email},
            {"密碼":password}
        ]
    })
    #找不到對應的資料，跳到登入失敗
    if result==None:
        return redirect("/error?msg=帳號或密碼錯誤")
    #登入成功，在session紀錄會員資訊，並導向會員頁面
    session["暱稱"]=result["暱稱"]
    return redirect("/member")


@app.route("/welcome")
def welcome():
    return render_template("welcome.html")

@app.route("/member")
def member():
    if "暱稱" in session:
        return render_template("member.html")
    else:
        return redirect("/")
    
@app.route("/singout")
def singout():
    del session["暱稱"]
    return redirect("/")

#error?msg=錯誤訊息
@app.route("/error")
def error():
    message=request.args.get("msg","錯誤")
    return render_template("error.html",message=message)

app.run(port=3000) #()內可以設定埠號


