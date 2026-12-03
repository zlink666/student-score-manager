
import storage
from student import Student


def test_save_and_load_students(tmp_path, monkeypatch):
    """测试 Student 对象保存和读取"""

    # 1. 创建临时文件路径
    data_file = tmp_path / "students.json"
    temp_file = tmp_path / "students.tmp"

    # 2. 修改 storage 模块的文件路径
    monkeypatch.setattr(storage, "DATA_FILE", str(data_file))
    monkeypatch.setattr(storage, "TEMP_FILE", str(temp_file))

    # 3. 创建 Student 对象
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

    # 4. 测试保存
    result = storage.save_students(students)

    assert result is True

    # 5. 测试读取
    loaded_students = storage.load_students()

    # 6. 检查读取结果
    assert len(loaded_students) == 1

    # 检查读取结果是否为 Student 对象
    assert isinstance(loaded_students[0], Student)

    # 检查学生基本信息
    assert loaded_students[0].id == "1001"
    assert loaded_students[0].name == "张三"

    # 检查学生成绩
    assert loaded_students[0].get_scores() == {
        "python": 90,
        "c++": 85,
        "数学": 88
    }


def test_load_students_when_file_missing(tmp_path, monkeypatch):
    """测试文件不存在时返回空列表"""

    data_file = tmp_path / "missing.json"

    monkeypatch.setattr(storage, "DATA_FILE", str(data_file))

    students = storage.load_students()

    assert students == []


def test_load_students_with_invalid_json(tmp_path, monkeypatch):
    """测试 JSON 文件格式错误"""

    data_file = tmp_path / "students.json"

    monkeypatch.setattr(storage, "DATA_FILE", str(data_file))

    data_file.write_text("{ invalid json", encoding="utf-8")

    students = storage.load_students()

    assert students is None


def test_load_students_with_wrong_data_type(tmp_path, monkeypatch):
    """测试 JSON 数据类型错误"""

    data_file = tmp_path / "students.json"

    monkeypatch.setattr(storage, "DATA_FILE", str(data_file))

    data_file.write_text('{"name": "张三"}', encoding="utf-8")

    students = storage.load_students()

    assert students is None

