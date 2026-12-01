import json
import os
DATA_FILE="students.json"
TEMP_FILE = "students.tmp"
def load_students():
    try:
        with open(DATA_FILE,"r",encoding="utf_8") as file:
            students=json.load(file)
            if not isinstance(students,list):
               print("数据格式错误，学生数据应该是列表")
               return None
            return students
    except FileNotFoundError:
          print("数据文件不存在，将创建空学生列表")
          return []
    except json.JSONDecodeError as e:
          print(f"JSON 文件格式错误：{e}")
          return None
    except OSError as e:
         print(f"读取文件失败：{e}")
         return None
def save_students(students):
     try:
          with open(TEMP_FILE,"w",encoding="utf-8") as file:
               json.dump(
                    students,
                    file,
                    ensure_ascii=False,
                    indent=4
               )
          os.replace(TEMP_FILE,DATA_FILE)
          return True
     except OSError as e:
          print(f"保存学生数据失败：{e}")
          return False