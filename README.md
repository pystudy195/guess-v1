import random
import string

# 字符池：大小写字母 + 数字
char_pool = string.ascii_letters + string.digits

pwd_length = 8
password = ""

for _ in range(pwd_length):
    one = random.choice(char_pool)
    password += one

print("本次生成密码：", password)