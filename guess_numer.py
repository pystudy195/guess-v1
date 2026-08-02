from random import randint

# 初始化数据
min_num = 1
max_num = 100
max_chance = 8
best_record = float("inf")
target = randint(min_num, max_num)
guess_count = 0

print("=====升级猜数字游戏=====")
print(f"数字范围：{min_num}~{max_num}，最多{max_chance}次机会\n")

while guess_count < max_chance:
    try:
        user_input = int(input("请输入你猜测的数字："))
        guess_count += 1

        if user_input > target:
            print("猜大了！往小一点猜")
        elif user_input < target:
            print("猜小了！往大一点猜")
        else:
            print(f"\n恭喜猜对！一共使用{guess_count}次")
            if guess_count < best_record:
                best_record = guess_count
                print(f"刷新历史最佳记录：{best_record}次！")
            break

        remain = max_chance - guess_count
        print(f"剩余猜测次数：{remain}\n")

    except ValueError:
        print("输入无效，请输入纯数字！\n")

if guess_count >= max_chance and user_input != target:
    print(f"\n机会全部用完，正确数字是：{target}")
print(f"本局历史最少猜测次数：{best_record}")                  