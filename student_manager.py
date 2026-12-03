import logging
logger = logging.getLogger(__name__)
from constants import SUBJECTS
from student import Student
def show_student_detail(student):
    """展示单个学生的详细信息"""

    print(f"学号：{student.id}")
    print(f"姓名：{student.name}")

    for subject, score in student.get_scores().items():
        print(f"{subject}成绩：{score}")

def get_non_empty_input(prompt, error_message):
    while True:
        value = input(prompt).strip()

        if not value:
            print(error_message)
            continue

        return value
    

def add_student(students):
    """添加学生信息"""

    print("\n===== 添加学生 =====")

    # 1. 获取学号，检查是否重复
    while True:
        student_id = get_non_empty_input(
            "请输入学号：",
            "学号不能为空，请重新输入"
        )

        target = None

        for student in students:
            if student.id == student_id:
                target = student
                break

        if target is None:
            break

        print("该学号已经存在！")
        show_student_detail(target)
        logger.warning("添加学生失败，学号重复")

    # 2. 获取姓名
    name = get_non_empty_input(
        "请输入姓名：",
        "姓名不能为空，请重新输入"
    )

    # 3. 获取成绩
    scores = {}

    for subject in SUBJECTS:
        while True:
            try:
                score = float(input(f"请输入{subject}成绩："))

                if 0 <= score <= 100:
                    scores[subject] = score
                    break

                else:
                    print("成绩必须在0到100之间")

            except ValueError:
                print("请输入正确的数字")

    # 4. 创建 Student 对象
    student = Student(
        student_id,
        name,
        scores
    )

    # 5. 添加学生
    students.append(student)

    print("学生添加成功")
    logger.info("学生添加成功")

    show_student_detail(student)

    return True


def show_student(students):
    if not students:
        print("没有学生信息")
        return
    for index,student in enumerate(students,start=1):
        print(f"第{index}名学生")
        show_student_detail(student)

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
            if keyword==student.id:
                show_student_detail(student)
                found=True
                break
        elif choice=="2":
            if keyword==student.name:
                show_student_detail(student)
                found=True
    if found:
        logger.info("学生查询成功")
    else:
        print("没有找到该学生")
        logger.warning("学生查询失败，未找到匹配学生")

def update_student(students):
    if not students:
        print("学生信息为空")
        return
    student_id = input("请输入学生学号：").strip()
    target=None
    for student in students:
        if student_id==student.id:
            target=student
            break
    if target is None:
        print("没有找到该学生")
        logger.warning("修改学生失败，未找到目标学生")
        return
    show_student_detail(target)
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
        new_name = get_non_empty_input(
            "请输入新姓名：",
            "姓名不能为空，请重新输入"
        )
        target.name=new_name
        print("姓名修改成功")
        logger.info("学生姓名修改成功")
    elif choice=="2":
        while True:
            subject = input("请输入需要修改的科目：").strip()
            if subject not in SUBJECTS:
                print("科目不存在，请重新输入")
                continue
            try:
                new_score = float(input("请输入新成绩："))
            except ValueError:
                print("请输入正确的数字")
                continue
            if target.update_score(subject, new_score):
                print("成绩修改成功")
                logger.info("学生成绩修改成功")
                break
    show_student_detail(target)
    return True
  

def delete_student(students):
    if not students:
            print("学生信息为空")
            logger.warning("删除学生失败，学生列表为空")
            return
    student_id=input("请输入要删除的学生学号")
    target=None
    for student in students:
        if student_id==student.id:
            target=student
            break
    if target is None:
        print("未找到学生信息")
        logger.warning("删除学生失败，未找到目标学生")
        return
    else:
        show_student_detail(target)
        while True:
            confirm=input("是否确认删除该学生：y确认，n取消")
            if confirm=="y":
                students.remove(target)
                print("删除成功")
                logger.info("学生删除成功")
                return True
            elif confirm=="n":
                print("已取消删除")
                logger.info("用户取消删除操作")
                return False
            else:
                print("请重新输入")
                continue