# 固定绝对路径：你的D盘文件夹
file_path = r"D:\Code Study\Notes\todo_task.txt"

# 读取本地保存的待办任务
def load_todo():
    todo_list = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines:
                todo_list.append(line.strip())
    except FileNotFoundError:
        # 文件没创建时不报错，返回空列表
        pass
    return todo_list

# 保存待办到本地txt文件
def save_todo(todo_list):
    with open(file_path, "w", encoding="utf-8") as f:
        for task in todo_list:
            f.write(task + "\n")

# 展示菜单
def show_menu():
    print("===== 待办清单V3 =====")
    print("1. 添加任务")
    print("2. 查看全部任务")
    print("3. 删除任务")
    print("4. 退出程序")
    print("======================")

def main():
    # 程序启动自动读取本地历史任务
    todo_list = load_todo()
    while True:
        show_menu()
        choice = input("请输入操作序号：")
        if choice == "1":
            task = input("输入要添加的任务：")
            todo_list.append(task)
            save_todo(todo_list)
            print("添加成功！")
        elif choice == "2":
            print("\n你的待办：")
            if len(todo_list) == 0:
                print("暂无任务")
            else:
                for idx, item in enumerate(todo_list, start=1):
                    print(f"{idx}. {item}")
            print()
        elif choice == "3":
            # 删除任务
            print("\n现有任务：")
            for idx, item in enumerate(todo_list, start=1):
                print(f"{idx}. {item}")
            try:
                num = int(input("输入要删除的任务序号："))
                if 1 <= num <= len(todo_list):
                    del todo_list[num-1]
                    save_todo(todo_list)
                    print("删除完成")
                else:
                    print("序号超出范围")
            except ValueError:
                print("请输入合法数字")
        elif choice == "4":
            print("程序退出，任务已自动保存")
            break
        else:
            print("输入错误，请重选")

if __name__ == "__main__":
    main()