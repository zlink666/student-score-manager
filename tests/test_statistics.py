
from student import Student
from scores_statistics import scores_statistics, rank_students


def test_scores_statistics(capsys):
    """测试成绩统计"""

    # 创建 Student 对象
    students = [
        Student(
            "1001",
            "张三",
            {
                "python": 90,
                "c++": 85,
                "数学": 88
            }
        ),
        Student(
            "1002",
            "李四",
            {
                "python": 78,
                "c++": 92,
                "数学": 80
            }
        ),
        Student(
            "1003",
            "王五",
            {
                "python": 95,
                "c++": 89,
                "数学": 96
            }
        )
    ]

    # 调用成绩统计函数
    scores_statistics(students)

    # 获取程序输出
    captured = capsys.readouterr()

    # 检查学生人数
    assert "学生总人数：3" in captured.out

    # 检查个人总分
    assert "263" in captured.out
    assert "250" in captured.out
    assert "280" in captured.out

    # 检查个人平均分
    assert "87.67" in captured.out
    assert "83.33" in captured.out
    assert "93.33" in captured.out

    # 检查及格率
    assert "100.00%" in captured.out


def test_rank_students(capsys):
    """测试成绩排名"""

    students = [
        Student(
            "1001",
            "张三",
            {
                "python": 90,
                "c++": 85,
                "数学": 88
            }
        ),
        Student(
            "1002",
            "李四",
            {
                "python": 78,
                "c++": 92,
                "数学": 80
            }
        ),
        Student(
            "1003",
            "王五",
            {
                "python": 95,
                "c++": 89,
                "数学": 96
            }
        )
    ]

    # 保存原来的学生顺序
    original_students = students.copy()

    # 执行排名
    rank_students(students)

    # 获取输出
    captured = capsys.readouterr()

    # 检查排名顺序
    assert captured.out.index("王五") < captured.out.index("张三")
    assert captured.out.index("张三") < captured.out.index("李四")

    # 检查总分
    assert "280" in captured.out
    assert "263" in captured.out
    assert "250" in captured.out

    # 检查原列表没有被修改
    assert students == original_students



