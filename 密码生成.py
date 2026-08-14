import random
import string

# 基础字符：大小写+数字
base = string.ascii_letters + string.digits
special_chars = "!@#$%^&*()_+-="

length = int(input("请输入密码长度："))
use_special = input("是否添加特殊符号(y/n)：")

char_pool = base
if use_special == "y":
    char_pool += special_chars

password = ""
for _ in range(length):
    one_char = random.choice(char_pool)
    password += one_char

print("生成的密码：", password)