import unittest
from student_system import StudentSystem

class TestStudentSystem(unittest.TestCase):

    def setUp(self):
        self.system = StudentSystem()

    def test_add_student(self):
        self.system.add_student("Tom", 90)
        self.assertEqual(self.system.get_score("Tom"), 90)

    def test_delete_student(self):
        self.system.add_student("Jack", 80)
        self.system.delete_student("Jack")
        self.assertEqual(
            self.system.get_score("Jack"),
            "学生不存在"
        )

    def test_average_score(self):
        self.system.add_student("A", 80)
        self.system.add_student("B", 100)
        self.assertEqual(
            self.system.average_score(),
            90
        )

if __name__ == '__main__':
    unittest.main()