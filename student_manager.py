SUBJECTS=("python","c++","数学")
def add_student(students):
    """添加学生信息"""
    print("\n===== 添加学生 =====")
    # 1. 获取学号
    while True:
        student_id = input("请输入学号：").strip()
        if not student_id:
                print("输入错误，请重新输入")
                continue
        duplicate = False
        for student in students:
            if student["id"] == student_id:
                print("该学号已经存在！")
                print(student)
                duplicate = True
                break
        if duplicate:
            continue
        break
    # 4. 获取学生姓名
    while True:
        name = input("请输入姓名：").strip()
        if not name:
            print("姓名不能为空，请重新输入！")
            continue
        break
    # 5. 创建一个空字典，用来保存成绩
    scores = {}
    for subject in SUBJECTS:
        while True:
            try:
                score=float(input(f"请输入{subject}成绩："))
                if 0<=score<=100:
                    scores[subject]=score
                    break
                else:
                    print("输入有误")
            except ValueError:
                print("请输入正确的数字")
    # 7. 创建学生字典
    student={
        "id":student_id,
        "name":name,
        "scores":scores
    }
    students.append(student)
    # 9. 提示添加成功
    print("学生添加成功")
    print(f"学号：{student['id']}")
    print(f"姓名：{student['name']}")
    for subject,score in student["scores"].items():
        print(f"{subject}:{score}")

def show_student(students):
    if not students:
        print("没有学生信息")
        return
    for index,student in enumerate(students,start=1):
        print(f"第{index}名学生")
        print(f"学号：{student["id"]}")
        print(f"姓名：{student["name"]}")
        for subject,score in student["scores"].items():
            print(f"{subject}成绩：{score}")

def search_student(students):
    if not students:
        print("学生信息为空")
        return
    print("1.根据学号查询")
    print("2.根据姓名查询")
    while True:
        choice=input("请选择查询方式").strip()
        if choice not in ("1","2"):
            print("请重新输入")
            continue
        else:
            break
    keyword=input("请输入")
    found=False
    for student in students:
        if choice=="1":
            if keyword==student["id"]:
                print(f"学号：{student["id"]}")
                print(f"姓名：{student["name"]}")
                for subject,score in student["scores"].items():
                    print(f"{subject}成绩：{score}")
                found=True
                break
        elif choice=="2":
            if keyword==student["name"]:
                print(f"学号：{student["id"]}")
                print(f"姓名：{student["name"]}")
                for subject,score in student["scores"].items():
                    print(f"{subject}成绩：{score}")
                found=True
    if found==False:
        print("没有找到该学生")

def update_student(students):
    if not students:
        print("学生信息为空")
        return
    student_id = input("请输入学生学号：").strip()
    target=None
    for student in students:
        if student_id==student["id"]:
            target=student
            break
    if target is None:
        print("没有找到该学生")
        return
    print(f"学号：{target["id"]}")
    print(f"姓名：{target["name"]}")
    for subject,score in target["scores"].items():
        print(f"{subject}成绩：{score}")
    print("\n1. 修改姓名")
    print("2. 修改成绩")
    while True:
        choice=input("请输入修改项目").strip()
        if choice not in ("1","2"):
            print("请重新输入")
            continue
        else:
            break
    if choice=="1":
        new_name=input("请输入新姓名")
        target["name"]=new_name
    elif choice=="2":
        subject=input("请输入需要修改的科目")
        new_score=float(input("请输入新成绩"))
        target["scores"][subject]=new_score
        print("修改成功")
    print(f"学号：{target["id"]}")
    print(f"姓名：{target["name"]}")
    for subject,score in target["scores"].items():
        print(f"{subject}成绩：{score}")

def delete_student(students):
    if not students:
            print("学生信息为空")
            return
    student_id=input("请输入要删除的学生学号")
    target=None
    for student in students:
        if student_id==student["id"]:
            target=student
            break
    if target is None:
        print("未找到学生信息")
        return
    else:
        print(f"学号：{target["id"]}")
        print(f"姓名：{target["name"]}")
        for subject,score in target["scores"].items():
            print(f"{subject}成绩：{score}")
        while True:
            confirm=input("是否确认删除该学生：y确认，n取消")
            if confirm=="y":
                students.remove(target)
                print("删除成功")
                return
            elif confirm=="n":
                break
            else:
                print("请重新输入")
                continue