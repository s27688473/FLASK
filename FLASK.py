from flask import Flask
from flask import request  #獲取用戶登入訊息
from flask import redirect  #將用戶導向另一個網址
from flask import render_template  #樣板引擎
from flask import session  #使用者狀態管理
import json

app=Flask(
    __name__,  #建立Application物件
    static_folder="static",  #靜態檔案的資料夾名稱
    static_url_path="/"  #靜態檔案對應的網址路徑:http://127.0.0.1:3000/檔案名稱
)

#建立網站首頁的回應方式
@app.route("/helloflask")  #路徑/helloflask的路由範例
def helloflask():  #建立路徑/helloflask對應的處理函式
    return "hi~"

#動態路由設定(根據使用者名稱回應不同訊息)
@app.route("/user/<name>")  #<>內為參數名稱
def getUser(name):
    return"Hello"+name

#通訊協定:透過後端以及網路環境決定使用http或https
#主機名稱:購買網域、設定DNS紀錄、應用AWS雲端服務決定主機名稱
#埠號:透過後端程式或設定檔決定，https預設443(不顯示)
#路徑:透過後端程式或設定檔決定
#要求字串:透過後端程式決定
#網址:通訊協定://主機名稱:埠號/路徑?要求字串

#請求HTTP Request
@app.route("/userdata")
def userdata():
    print("請求方法",request.method)
    print("通訊協定",request.scheme)
    print("主機名稱",request.host)
    print("路徑",request.path)
    print("完整的網址",request.url)
    print("瀏覽器和作業系統",request.headers.get("user-agent"))
    print("語言偏好",request.headers.get("accept-language"))
    print("引薦網址",request.headers.get("referrer"))
    return "我偷走你的資料囉"

#根據不同語言的使用者，反饋不同的內容
@app.route("/language")
def language():
    lang=request.headers.get("accept-language")  #根據偏好語言，給予使用者不同的文字
    if lang.startswith("en"):
        return "Hello"
    elif lang.startswith("zh"):
        return "您好" 
    else:
        return "!@#$%^&*()" 

#要求字串處理(在網址後面輸入/getsum?min=某數&max=某數)
@app.route("/getsum")
def getsum():
    max=request.args.get("max",100)  #輸入max值，若未輸入則預設值為100
    maxnum=int(max)
    min=request.args.get("min",1)  #輸入min值，若未輸入則預設值為1
    minnum=int(min)
    x=0
    for i in range(minnum,maxnum+1):
        x+=i
    return render_template("getsum.html",answer=x)

#利用redirect將用戶分類並導向不同網址
@app.route("/who")
def who():
    lang=request.headers.get("accept-language")
    if lang.startswith("en"):
        return redirect("/en/")
    elif lang.startswith("zh"):
        return redirect("/zh/")
@app.route("/en/")
def index_english():
    return json.dumps({  #換個口味，用json格式字串做回應
        "status":"ok",
        "text":"Hello World"
    })
@app.route("/zh/")
def index_chinese():
    return json.dumps({
        "status":"ok",
        "text":"你好，歡迎光臨"
    },ensure_ascii=False)  #指示不要用ASCII編碼處理中文

#樣板引擎(適合搭配前端語言使用)
#必須新增一個資料夾名為templates，並將需要讀取的檔案放入其中
@app.route("/practice")
def practice():
    return render_template("practice.html",name="小王")  #在資料夾templates中讀取practice.html，並將參數name代入前端

#利用樣板引擎製作首頁
@app.route("/")
def index():
        return redirect("/templates")
@app.route("/templates")
def templates():
    return render_template("templates.html")  #在資料夾templates中讀取templates.html
@app.route("/page2")
def page2():
    return render_template("page2.html")
@app.route("/input")
def input():
    name=request.args.get("name","")  #輸入name，若未填則預設空白
    return "歡迎光臨"+name

#連線方式
#GET:預設的方式(直接輸入網址、超連結、預設的表單)
#POST:通常用於相對機密的資料，例如帳密(特別設定的表單)
#使用GET方式處理路徑的對應函式
@app.route("/get",methods=["get"])  #等同於@app.route("/get")，因為預設就是get
def get():
    return "這是get方式"
#使用POST方式處理路徑的對應函式
@app.route("/post")
def post():
    return render_template("post.html")
@app.route("/post2",methods=["POST"])
def post2():
    name=request.form["name"]  #接收POST的語法
    return "歡迎光臨"+name

#保存使用者狀態
#設定金鑰
app.secret_key="123" #密鑰可以是任何字串，但不能讓其他人知道
#儲存資料並回應
@app.route("/hello")
def hello():
    name=request.args.get("name","")  #網址為/hello?name=XX
    session["username"]=name  #儲存資料username
    return "歡迎光臨"+name
@app.route("/talk")
def talk():
    name=session["username"]  #釋出資料username
    return name+"，很高興認識你"

#啟動網站伺服器
app.run(port=3000) #()內可以設定埠號

@app.route("/xyz")
def xyz():
    return render_template("xyz.html")  















