

class Student:
    name: str
    score: int


class Students:
    students : list[Student]

    def add_student(self, student: Student):
        self.students.append(student)

    def average_score(self):
        total_score = 0
        for student in self.students:
            total_score += student.score

        average_score = total_score/len(self.students)
        return average_score
    

student1 = ("Danish", 80)
student2 = ("Abid", 75)

student_manager = Students()
student_manager.add_student(student1)
student_manager.add_student(student2)

average_score = student_manager.average_score()

print(f"Average score is : {average_score}")


