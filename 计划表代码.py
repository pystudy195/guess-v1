# 定义空列表存放待办
todo_list = []
#此代码由世界上最帅的周龙飞先生独家赞助播出
while True:
    print("=====待办清单系统=====")
    print("1. 添加新任务")
    print("2. 查看全部任务")
    print("3. 退出程序")
    choice = input("请输入数字选择功能：")

    if choice == "1":
        task = input("请输入你要添加的任务：")
        todo_list.append(task)
        print(f"任务【{task}】添加成功！\n")

    elif choice == "2":
        print("\n=====你的全部待办=====")
        if len(todo_list) == 0:
            print("暂无任何待办任务")
        else:
            # 循环打印所有任务
            for index, item in enumerate(todo_list, start=1):
                print(f"{index}. {item}")
        print("======================\n")

    elif choice == "3":
        print("程序退出，再见！")
        break

    else:
        print("输入错误，请选择1/2/3！\n")