from logging_config import setup_logging
from student_manager import(
    add_student,
    search_student,
    show_student,
    update_student,
    delete_student
)
from scores_statistics import (scores_statistics,rank_students)
from storage import load_students,save_students
SUBJECTS=("python","c++","数学")
def show_menu():
    """显示系统主菜单"""
    print("=" * 40)
    print("学生成绩管理系统")
    print("=" * 40)
    print("1. 添加学生")
    print("2. 查看所有学生")
    print("3. 查询学生")
    print("4. 修改学生信息")
    print("5. 删除学生")
    print("6. 成绩统计")
    print("7. 成绩排名")
    print("0. 退出系统")
    print("=" * 40)


def main():
    """程序主函数"""
    students=load_students()
    if students is None:
        print("无法读取学生数据，程序停止运行！")
        return
    print(f"已读取{len(students)}名学生")
    while True:
        show_menu()
        choice = input("请输入你的选择：").strip()

        if choice == "1":
            print("你选择了：添加学生")
            result = add_student(students)
            if result:
                save_students(students)

        elif choice == "2":
            print("你选择了：查看所有学生")
            show_student(students)

        elif choice == "3":
            print("你选择了：查询学生")
            search_student(students)

        elif choice == "4":
            print("你选择了：修改学生信息")
            result = update_student(students)
            if result:
                    save_students(students)

        elif choice == "5":
            print("你选择了：删除学生")
            result = delete_student(students)
            if result:
                 save_students(students)

        elif choice == "6":
            print("你选择了：成绩统计")
            scores_statistics(students)

        elif choice == "7":
            print("你选择了：成绩排名")
            rank_students(students)

        elif choice == "0":
            print("感谢使用学生成绩管理系统！")
            break

        else:
            print("输入错误，请重新选择！")


        
if __name__ == "__main__":
    setup_logging()
    main()