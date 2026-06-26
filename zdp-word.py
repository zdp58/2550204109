# todo_manager.py
import sys
from datetime import datetime
from enum import Enum

class Priority(Enum):
    HIGH = "高"
    MEDIUM = "中"
    LOW = "低"

class TodoItem:
    def __init__(self, content, priority, due_date):
        self.content = content
        self.priority = priority
        self.due_date = due_date
        self.completed = False
        self.created_at = datetime.now()

    def __str__(self):
        status = "✓" if self.completed else "✗"
        return f"[{status}] {self.content} (优先级: {self.priority.value}, 截止: {self.due_date})"

class TodoManager:
    def __init__(self):
        self.todos = []

    def add_item(self):
        """添加新的待办事项"""
        print("\n--- 添加待办事项 ---")
        try:
            content = input("请输入事项内容: ").strip()
            if not content:
                print("错误：内容不能为空")
                return

            priority_input = input("优先级(高/中/低): ").strip().upper()
            priority_map = {"高": Priority.HIGH, "中": Priority.MEDIUM, "低": Priority.LOW}
            priority = priority_map.get(priority_input, Priority.MEDIUM)

            due_date = input("截止日期(YYYY-MM-DD): ").strip()
            datetime.strptime(due_date, "%Y-%m-%d")  # 验证日期格式

            self.todos.append(TodoItem(content, priority, due_date))
            print("\n✅ 待办事项添加成功！")
        except ValueError:
            print("错误：日期格式应为YYYY-MM-DD")
        except Exception as e:
            print(f"错误：{str(e)}")

    def view_items(self):
        """查看所有待办事项"""
        if not self.todos:
            print("\n当前没有待办事项")
            return

        print("\n--- 待办事项列表 ---")
        print(f"{'序号':<5}{'状态':<8}{'内容':<30}{'优先级':<10}{'截止日期':<12}")
        print("-" * 65)

        for i, item in enumerate(self.todos, 1):
            status = "已完成" if item.completed else "未完成"
            print(f"{i:<5}{status:<8}{item.content[:28]:<30}{item.priority.value:<10}{item.due_date:<12}")

    def complete_item(self):
        """标记待办事项为已完成"""
        self.view_items()
        if not self.todos:
            return

        try:
            index = int(input("\n请输入要标记为完成的序号: ")) - 1
            if 0 <= index < len(self.todos):
                if self.todos[index].completed:
                    print("该事项已经是完成状态")
                else:
                    self.todos[index].completed = True
                    print("\n✅ 已标记为已完成！")
            else:
                print("错误：无效的序号")
        except ValueError:
            print("错误：请输入有效的数字序号")

    def delete_item(self):
        """删除指定的待办事项"""
        self.view_items()
        if not self.todos:
            return

        try:
            index = int(input("\n请输入要删除的序号: ")) - 1
            if 0 <= index < len(self.todos):
                deleted_item = self.todos.pop(index)
                print(f"\n✅ 已删除: {deleted_item.content}")
            else:
                print("错误：无效的序号")
        except ValueError:
            print("错误：请输入有效的数字序号")

def main():
    manager = TodoManager()

    while True:
        print("\n===== 待办事项管理器 =====")
        print("1. 添加待办事项")
        print("2. 查看待办事项")
        print("3. 标记事项为已完成")
        print("4. 删除待办事项")
        print("5. 退出")

        choice = input("请选择操作(1-5): ").strip()

        if choice == "1":
            manager.add_item()
        elif choice == "2":
            manager.view_items()
        elif choice == "3":
            manager.complete_item()
        elif choice == "4":
            manager.delete_item()
        elif choice == "5":
            print("\n感谢使用，再见！")
            sys.exit()
        else:
            print("无效选择，请重新输入")

if __name__ == "__main__":
    main()