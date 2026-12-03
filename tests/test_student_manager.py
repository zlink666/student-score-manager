
from student import Student

from student_manager import (
    add_student,
    delete_student,
    update_student,
    search_student
)


def test_add_student(monkeypatch):
    """测试正常添加学生"""

    students = []

    # 模拟用户输入
    inputs = iter([
        "1001",
        "张三",
        "90",
        "85",
        "88"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )

    # 调用添加学生函数
    result = add_student(students)

    # 检查是否添加成功
    assert result is True
    assert len(students) == 1

    # 检查学生基本信息
    assert isinstance(students[0], Student)
    assert students[0].id == "1001"
    assert students[0].name == "张三"

    # 检查成绩
    assert students[0].get_scores() == {
        "python": 90,
        "c++": 85,
        "数学": 88
    }


def test_delete_student(monkeypatch):
    """测试删除学生"""

    students = [
        Student(
            "1001",
            "张三",
            {
                "python": 90,
                "c++": 85,
                "数学": 88
            }
        )
    ]

    inputs = iter(["1001", "y"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )

    result = delete_student(students)

    # 检查删除结果
    assert result is True
    assert len(students) == 0


def test_update_student_name(monkeypatch):
    """测试修改学生姓名"""

    students = [
        Student(
            "1001",
            "张三",
            {
                "python": 90,
                "c++": 85,
                "数学": 88
            }
        )
    ]

    # 模拟用户输入
    inputs = iter(["1001", "1", "李四"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )

    result = update_student(students)

    # 检查修改结果
    assert result is True
    assert students[0].name == "李四"


def test_update_student_score(monkeypatch):
    """测试修改学生成绩"""

    students = [
        Student(
            "1001",
            "张三",
            {
                "python": 90,
                "c++": 85,
                "数学": 88
            }
        )
    ]

    # 模拟用户输入
    inputs = iter(["1001", "2", "python", "95"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )

    result = update_student(students)

    # 检查修改结果
    assert result is True
    assert students[0].get_scores()["python"] == 95


def test_search_student_by_id(monkeypatch, capsys):
    """测试根据学号查询学生"""

    students = [
        Student(
            "1001",
            "张三",
            {
                "python": 90,
                "c++": 85,
                "数学": 88
            }
        )
    ]

    # 模拟用户输入
    inputs = iter(["1", "1001"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )

    search_student(students)

    # 获取程序输出
    captured = capsys.readouterr()

    # 检查查询结果
    assert "张三" in captured.out
    assert "1001" in captured.out
    assert "90" in captured.out
