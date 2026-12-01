SUBJECTS=("python","c++","数学")
def scores_statistics(students):
    if not students:
            print("没有学生信息")
            return
    print(f"学生总人数:{len(students)}")
    for student in students:
          scores=student["scores"]
          sum_score=sum(scores.values())
          count=len(scores)
          av=sum_score/count
          print(f"学生姓名：{student["name"]}")
          print(f"学生总分：{sum_score}")
          print(f"学生平均分：{av:.2f}")
    for subject in SUBJECTS:
          subject_scores=[student["scores"][subject] for student in students]
          count=len(subject_scores)
          av=sum(subject_scores)/count
          pass_count=0
          for score in subject_scores:
                if int(score)>=60:
                      pass_count+=1
          pass_rate = pass_count /count * 100
          print(f"\n科目：{subject}")
          print(f"平均分：{av:.2f}")
          print(f"及格人数：{pass_count}")
          print(f"及格率：{pass_rate:.2f}%")


def rank_students(students):
      if not students:
                  print("没有学生信息")
                  return
      rank_students=sorted(students,key=lambda student:sum(student["scores"].values()),reverse=True)
      for index,student in enumerate(rank_students,start=1):
             print(index)
             print(student["name"])
             print(student["id"])
             print(sum(student["scores"].valuea()))