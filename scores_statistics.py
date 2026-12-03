import logging
logger = logging.getLogger(__name__)
from constants import SUBJECTS
def scores_statistics(students):
    if not students:
            print("没有学生信息")
            logger.warning("成绩统计失败，学生列表为空")
            return
    print(f"学生总人数：{len(students)}")
    for student in students:
            total_score = student.get_total_score()
            average_score = student.get_average_score()
            print(f"学生姓名：{student.name}")
            print(f"学生总分：{total_score}")
            print(f"学生平均分：{average_score:.2f}")
    for subject in SUBJECTS:
            subject_scores = [
            student.get_scores()[subject]
            for student in students
            ]
            count = len(subject_scores)
            average_score = sum(subject_scores) / count
            pass_count = 0
            for score in subject_scores:
                  if score >= 60:
                        pass_count += 1
            pass_rate = pass_count / count * 100
            print(f"\n科目：{subject}")
            print(f"平均分：{average_score:.2f}")
            print(f"及格人数：{pass_count}")
            print(f"及格率：{pass_rate:.2f}%")
    logger.info("学生成绩统计完成")

def rank_students(students):
      if not students:
            print("没有学生信息")
            logger.warning("成绩排名失败，学生列表为空")
            return
      ranked_students = sorted(
            students,
            key=lambda student: student.get_total_score(),
            reverse=True
            )
      for index, student in enumerate(ranked_students, start=1):
            total_score = student.get_total_score()
            print(f"\n第 {index} 名")
            print(f"姓名：{student.name}")
            print(f"学号：{student.id}")
            print(f"总分：{total_score}")
      logger.info("学生成绩排名完成")