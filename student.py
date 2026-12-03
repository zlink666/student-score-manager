class Student:
    def __init__(self,student_id,name,scores):
        self.id = student_id
        self.name = name
        self.__scores = scores.copy()
    def get_total_score(self):
        return sum(self.__scores.values())
    def get_average_score(self):
        if not self.__scores:
            return 0
        return self.get_total_score() / len(self.__scores)
    def get_scores(self):
        return self.__scores.copy()
    def update_score(self, subject, score):
        if subject not in self.__scores:
            print("科目不存在")
            return False
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            print("成绩必须是数字")
            return False
        if not 0 <= score <= 100:
            print("成绩必须在0到100之间")
            return False
        self.__scores[subject] = score
        return True
    def show_info(self):
        print(f"学号：{self.id}")
        print(f"姓名：{self.name}")
        for subject, score in self.__scores.items():
            print(f"{subject}成绩：{score}")
    
    def to_dict(self):
        """将 Student 对象转换为字典"""

        return {
            "id": self.id,
            "name": self.name,
            "scores": self.__scores.copy()
        }

    @classmethod
    def from_dict(cls, data):
        """根据字典创建 Student 对象"""

        return cls(
            data["id"],
            data["name"],
            data["scores"]
        )

