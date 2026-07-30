from random import *
s=randint(1,100)
t=0
while t!=s:
    t=int(input("请输入一个1-100之间的整数："))
    if t>s:
        print("猜大了")
    elif t<s:
        print("猜小了")
    else:
        print("恭喜你猜对了")
        