class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_average_grade(self):
        if not self.grades:
            return 0.0
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg_grade = self.get_average_grade()
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg_grade:.1f}"

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() <= other.get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()

    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() >= other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            print(
                f"Ошибка: {self.name} {self.surname} не может оценить {student.name} {student.surname} по курсу {course}")
            return None

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            print(f"Ошибка: {lecturer.name} {lecturer.surname} не является лектором")
            return None

        if course not in self.courses_in_progress:
            print(f"Ошибка: студент {self.name} {self.surname} не изучает курс {course}")
            return None

        if course not in lecturer.courses_attached:
            print(f"Ошибка: лектор {lecturer.name} {lecturer.surname} не ведёт курс {course}")
            return None

        if grade < 1 or grade > 10:
            print(f"Ошибка: оценка {grade} должна быть от 1 до 10")
            return None

        if course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]

        return grade

    def get_average_grade(self):
        if not self.grades:
            return 0.0
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg_grade = self.get_average_grade()
        courses_progress = ", ".join(self.courses_in_progress)
        finished = ", ".join(self.finished_courses) if self.finished_courses else "Нет"
        return (f"Имя: {self.name}\nФамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade:.1f}\n"
                f"Курсы в процессе изучения: {courses_progress}\n"
                f"Завершенные курсы: {finished}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() <= other.get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()

    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() >= other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()


def average_student_grade(students, course_name):
    all_grades = []
    for student in students:
        if course_name in student.grades:
            all_grades.extend(student.grades[course_name])

    if not all_grades:
        print(f"Нет оценок по курсу {course_name}")
        return None

    return sum(all_grades) / len(all_grades)


def average_lecturer_grade(lecturers, course_name):
    all_grades = []
    for lecturer in lecturers:
        if course_name in lecturer.grades:
            all_grades.extend(lecturer.grades[course_name])

    if not all_grades:
        print(f"Нет оценок по курсу {course_name}")
        return None

    return sum(all_grades) / len(all_grades)


if __name__ == "__main__":
    lecturer = Lecturer('Иван', 'Иванов')
    reviewer = Reviewer('Пётр', 'Петров')
    print(isinstance(lecturer, Mentor))
    print(isinstance(reviewer, Mentor))
    print(lecturer.courses_attached)
    print(reviewer.courses_attached)

    student = Student('Алёхина', 'Ольга', 'Ж')
    student.courses_in_progress += ['Python', 'Java']
    lecturer.courses_attached += ['Python', 'C++']
    reviewer.courses_attached += ['Python', 'C++']

    print(student.rate_lecture(lecturer, 'Python', 7))
    print(student.rate_lecture(lecturer, 'Java', 8))
    print(student.rate_lecture(lecturer, 'C++', 8))
    print(student.rate_lecture(reviewer, 'Python', 6))

    print(lecturer.grades)

    print(reviewer)

    student.rate_lecture(lecturer, 'Python', 9)
    print(lecturer)

    reviewer.rate_hw(student, 'Python', 8)
    reviewer.rate_hw(student, 'Python', 9)
    print(student)

    lecturer2 = Lecturer('Петр', 'Петров')
    lecturer2.courses_attached += ['Python']
    student.rate_lecture(lecturer2, 'Python', 5)
    student.rate_lecture(lecturer2, 'Python', 6)
    print(lecturer > lecturer2)

    student1 = Student('Алёхина', 'Ольга', 'Ж')
    student1.courses_in_progress = ['Python', 'Git']
    student1.finished_courses = ['Введение в программирование']

    student2 = Student('Иванов', 'Иван', 'М')
    student2.courses_in_progress = ['Python', 'Java']
    student2.finished_courses = ['Основы Python']

    reviewer1 = Reviewer('Анна', 'Смирнова')
    reviewer1.courses_attached = ['Python', 'Git']

    reviewer2 = Reviewer('Дмитрий', 'Козлов')
    reviewer2.courses_attached = ['Java', 'Python']

    lecturer1 = Lecturer('Сергей', 'Белов')
    lecturer1.courses_attached = ['Python', 'Алгоритмы']

    lecturer2 = Lecturer('Елена', 'Новикова')
    lecturer2.courses_attached = ['Python', 'Java']

    reviewer1.rate_hw(student1, 'Python', 9)
    reviewer1.rate_hw(student1, 'Python', 8)
    reviewer1.rate_hw(student1, 'Git', 7)
    reviewer2.rate_hw(student2, 'Python', 10)
    reviewer2.rate_hw(student2, 'Java', 8)

    student1.rate_lecture(lecturer1, 'Python', 9)
    student1.rate_lecture(lecturer1, 'Python', 10)
    student2.rate_lecture(lecturer1, 'Python', 8)
    student2.rate_lecture(lecturer2, 'Python', 7)
    student2.rate_lecture(lecturer2, 'Java', 9)

    print(student1)
    print(student2)

    students_list = [student1, student2]
    avg_students = average_student_grade(students_list, 'Python')
    print(avg_students)

    lecturers_list = [lecturer1, lecturer2]
    avg_lecturers = average_lecturer_grade(lecturers_list, 'Python')
    print(avg_lecturers)