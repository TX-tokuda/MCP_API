import os
from dataclasses import dataclass
import json
import requests

'''
# list
numbers = [1,2,3]
print(numbers[0])
numbers.append(4)
print(numbers)

#dict
user : dict[str,int,bool,list]
user ={
    "name":"taro",
    "age":12,
    "is_enginier":True,
    "list":["a","b",3]
}

print(user["name"])
print(user.get("e-mail","未登録"))

user["e-mail"]="aaa@mail.com"
print(user)

user_str = json.dumps(user)
user_dict = json.loads(user_str)
print(user_dict)

print(user.keys())
print(user.values())
print(user.items())

for k,v in user.items():
    print(k)
    print(v)

for k in user.items():
    print(k)
    m,l = k
    print(m,l)

###応用編
print("ここから応用編")
users = [
    {"name": "Taro", "age": 27},
    {"name": "Hanako", "age": 25},
    {"name": "Jiro"}
]

for user in users:
    for k, v in user.items():
        print(k, v)

##
result = [u["name"] for u in users if "age" in u]
print("result=",result)

###
print("inの使い方")
u = {"name": "Taro", "age": 27}

print("age" in u)
print(27 in u)
print(27 in u.values())

@dataclass
class User:
    name : str
    age : int

user1 = User(name="taro",age=8)
#print(user1)
'''

###ここからリクエストの学習
print("リクエスト学習_ここから")

##res = requests.get("https://httpbin.org/get")
#print("res=",res)

## resに何が入っているかチェック
#print(res.json().keys())
#print(res.json().values())
#print("res.json=", res.json())

## クエリパラメータ
#params = {"name": "taro", "age": 27}
#res = requests.get("https://httpbin.org/get",params=params)
#print(res.json()['args'])

## POST
#payload = {"name": "taro", "age": 27}

#res_post = requests.post("https://httpbin.org/post",json=payload)
#print(res_post.json()['json'])

'''
try:
    payload={"name":"taiki","data":"data"}
    params={"name":"name"}
    res = requests.post("https://httpbin.org/post",params=params,payload=payload,timeout=5)
    data = res.json()
except requests.exceptions.RequestException as e:
    print(e)
'''

try:
    res = requests.post(
    "http://localhost:8000/chat",
    json={"message": "123と456を足して"}
    )   
    print(res.status_code)
    print(res.json())
except requests.exceptions.RequestException as e:
    print(e)

print(res.status_code)
print(res.json())

'''
dataa = {"a": 1, "b": 2}
def f(a,b):
    print(a,b)

f(**dataa)
'''
    
