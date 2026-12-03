import json
import os
import logging
from constants import SUBJECTS
from student import Student
from constants import validate_student
logger = logging.getLogger(__name__)
DATA_FILE="students.json"
TEMP_FILE = "students.tmp"


def load_students():
    """读取学生数据"""

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            student_data = json.load(file)

        # 检查最外层数据类型
        if not isinstance(student_data, list):
            logger.error("数据格式错误，学生数据应该是列表")
            return None

        # 检查每个学生的数据
        for student in student_data:
            if not validate_student(student):
                logger.error("学生数据不符合规范")
                return None

        # 将字典转换成 Student 对象
        students = [
            Student.from_dict(student)
            for student in student_data
        ]

        logger.info("学生数据读取成功")

        return students

    except FileNotFoundError:
        logger.info("数据文件不存在，将创建空学生列表")
        return []

    except json.JSONDecodeError:
        logger.exception("JSON 文件格式错误")
        return None

    except OSError:
        logger.exception("读取文件失败")
        return None

    
def save_students(students):
     try:
          student_data = [
               student.to_dict()
               for student in students
          ]

          with open(TEMP_FILE,"w",encoding="utf-8") as file:
               json.dump(
                    student_data,
                    file,
                    ensure_ascii=False,
                    indent=4
               )
          os.replace(TEMP_FILE,DATA_FILE)
          logger.info("学生数据保存成功")
          return True
     except OSError as e:
          logger.exception("学生数据保存失败")
          return False