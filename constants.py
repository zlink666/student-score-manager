SUBJECTS = ("python", "c++", "数学")

def validate_student(student):
    """检查学生数据是否合法"""

    # 1. 检查学生是否为字典
    if not isinstance(student, dict):
        return False

    # 2. 检查学号
    student_id = student.get("id")

    if not isinstance(student_id, str):
        return False

    if not student_id.strip():
        return False

    # 3. 检查姓名
    name = student.get("name")

    if not isinstance(name, str):
        return False

    if not name.strip():
        return False

    # 4. 检查成绩是否为字典
    scores = student.get("scores")

    if not isinstance(scores, dict):
        return False

    # 5. 检查科目是否完整
    if set(scores.keys()) != set(SUBJECTS):
        return False

    # 6. 检查每门成绩
    for score in scores.values():

        if isinstance(score, bool):
            return False

        if not isinstance(score, (int, float)):
            return False

        if not 0 <= score <= 100:
            return False

    # 所有检查通过
    return True
