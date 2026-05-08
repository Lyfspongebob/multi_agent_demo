class StudentSystem:

    def __init__(self):
        self.students = {}

    def add_student(self, name, score):
        self.students[name] = score

    def get_score(self, name):
        return self.students.get(name, "学生不存在")

    def delete_student(self, name):
        if name in self.students:
            del self.students[name]
            return True
        return False

    def average_score(self):
        if not self.students:
            return 0
        return sum(self.students.values()) / len(self.students)