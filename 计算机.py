# Day10 简易计算器，函数封装
def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    if b == 0:
        return "错误：除数不能为0"
    return a / b


print("简易计算器，支持 + - * /")
num1 = float(input("请输入第一个数字："))
op = input("请输入运算符(+ - * /)：")
num2 = float(input("请输入第二个数字："))

result = None
if op == "+":
    result = add(num1, num2)
elif op == "-":
    result = sub(num1, num2)
elif op == "*":
    result = mul(num1, num2)
elif op == "/":
    result = div(num1, num2)
else:
    result = "运算符输入错误"

print(f"计算结果：{result}")