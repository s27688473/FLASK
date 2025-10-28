import pymongo  #載入mongodb模組
from bson.objectid import ObjectId
#連線到MongoDB雲端資料庫
client=pymongo.MongoClient("mongodb+srv://s27688473:gosick0210@cluster0.qyhrg4b.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
db=client.test  #選擇操作test資料庫
collection=db.users  #選擇操作users集合

#MongoDB三層式結構
#資料庫(database)，例如:A網站
#集合(collention)，例如:A網站>會員資料、A網站>文章資料
#文件(document)，例如:A網站>會員資料>帳號密碼、A網站>文章資料>文章一

#新增一筆資料
x=collection.insert_one({  #json格式
    "name":"小王",
    "gender":"男",
    "age":"15"
})
#新增多筆資料
y=collection.insert_many([{
    "name":"小明",
    "gender":"男",
    "age":"17"
    },
    {
    "name":"小美",
    "gender":"女",
    "age":"16"
}])
print(x.inserted_id)  #取得資料編號
print(y.inserted_ids)  #取得多筆資料編號
print("資料新增成功")
z=collection.find_one
print(z)

#取得文件中的第一筆資料
data=collection.find_one()
print(data)
#根據編號取得文件資料
data2=collection.find_one(
    ObjectId("65faa0374ddd6e1baeb378e6")
)
print(data2)
#取得文件中的欄位資料
print(data["_id"])
print(data["name"])
#取得集合中的所有文件資料
cursor=collection.find()
print(cursor)  #尚未取得資料，需用迴圈抓出資料
for alldata in cursor:
    print(alldata)
    print(alldata["name"])  #可指定欄位
#更新集合中的一筆資料
result=collection.update_one(
    {"name":"小王"},  #搜尋條件，若多筆符合則挑最前面的
{   "$set":
    {"身高":"170"}  #更新資料，若資料內沒有，則新增資料
})
print("符合條件的文件數量:",result.matched_count)
print("實際更新的文件數量:",result.modified_count)
#更新集合中的多筆資料
result=collection.update_many(
    {"name":"小王"},  #搜尋條件，可支援多筆資料
{   "$set":
    {"身高":170}  #更新資料，若資料內沒有，則新增資料
})
print("符合條件的文件數量:",result.matched_count)
print("實際更新的文件數量:",result.modified_count)
#刪除資料中的欄位
result=collection.update_one(
    {"name":"小王"},
{   "$unset":
    {"身高":"123"}  #因為是刪除欄位，所以後面的值不重要可以隨便打，也可空白
})
print("符合條件的文件數量:",result.matched_count)
print("實際更新的文件數量:",result.modified_count)
#利用四則運算更薪資料
result=collection.update_one(
    {"name":"小王"},
{   "$inc":  #加法
    {"age":11}  #若要減法則用-1
})
print("符合條件的文件數量:",result.matched_count)
print("實際更新的文件數量:",result.modified_count)
result=collection.update_one(
    {"name":"小王"},
{   "$mul":  #乘法
    {"age":0.5}
})
print("符合條件的文件數量:",result.matched_count)
print("實際更新的文件數量:",result.modified_count)

#刪除一整筆文件資料
result=collection.delete_one({
    "name":"小林"  #搜尋一筆符合條件的資料並刪除，若多筆符合則挑最前面的
})
print("刪除的文件數量:",result.deleted_count)
#刪除多筆文件資料
result=collection.delete_many({
    "age":"12"  #搜尋符合條件的資料並刪除
})
print("刪除的文件數量:",result.deleted_count)

#篩選一筆文件資料
result=collection.find_one({
    "gender":"男"  #篩選一筆符合條件的資料，若多筆符合則挑最前面的
})
print("取得的資料:",result)
#篩選多筆文件資料
cursor=collection.find({
    "gender":"男"
})
print(cursor)
for alldata in cursor:
    print(alldata)
#複合篩選條件
result=collection.find_one({
    "$and":[  #同時符合
    {"gender":"男"},
    {"age":17} 
    ]
})
print("取得的資料:",result)
result=collection.find_one({
    "$or":[  #任一符合
    {"gender":"男"},
    {"age":16} 
    ]
})
print("取得的資料:",result)
#資料由大到小排序
cursor=collection.find({},sort=
    [("age",pymongo.DESCENDING)  #排序條件為年齡，排序方式由大到小
])
print(cursor)
for alldata in cursor:
    print(alldata)
#資料由小到大排序
cursor=collection.find({},sort=
    [("age",pymongo.ASCENDING)  #排序條件為年齡，排序方式由小到大
])
print(cursor)
for alldata in cursor:
    print(alldata)