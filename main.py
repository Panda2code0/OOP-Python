class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer,
                      Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        avg_grade = self.calculate_average_grade()
        courses_in_progress_str = ', '.join(self.courses_in_progress)
        finished_courses_str = ', '.join(self.finished_courses)

        result = f"Имя: {self.name}\nФамилия: {self.surname}\n"
        result += f"Средняя оценка за домашние задания: {avg_grade:.1f}\n"
        result += f"Курсы в процессе изучения: {courses_in_progress_str}\n"
        result += f"Завершенные курсы: {finished_courses_str}"

        return result

    def calculate_average_grade(self):
        total_grades = []
        for course_grades in self.grades.values():
            total_grades.extend(course_grades)
        if total_grades:
            return sum(total_grades) / len(total_grades)
        return 0

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.calculate_average_grade() == other.calculate_average_grade()

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.calculate_average_grade() < other.calculate_average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.calculate_average_grade() <= other.calculate_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.calculate_average_grade() > other.calculate_average_grade()

    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.calculate_average_grade() >= other.calculate_average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        base_info = super().__str__()
        avg_grade = self.calculate_average_grade()
        return f"{base_info}\nСредняя оценка за лекции: {avg_grade:.1f}"

    def calculate_average_grade(self):
        total_grades = []
        for course_grades in self.grades.values():
            total_grades.extend(course_grades)
        if total_grades:
            return sum(total_grades) / len(total_grades)
        return 0

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.calculate_average_grade() == other.calculate_average_grade()

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.calculate_average_grade() < other.calculate_average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.calculate_average_grade() <= other.calculate_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.calculate_average_grade() > other.calculate_average_grade()

    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.calculate_average_grade() >= other.calculate_average_grade()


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
            return 'Ошибка'

    def __str__(self):
        return super().__str__()


# Функции для подсчета средних оценок
def calculate_average_hw_grade(students, course):
    total_grades = []
    for student in students:
        if course in student.grades:
            total_grades.extend(student.grades[course])
    if total_grades:
        return sum(total_grades) / len(total_grades)
    return 0


def calculate_average_lecture_grade(lecturers, course):
    total_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            total_grades.extend(lecturer.grades[course])
    if total_grades:
        return sum(total_grades) / len(total_grades)
    return 0


# Проверка задания 1
print("=" * 50)
print("Задание № 1. Наследование")
print("=" * 50)
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor))  # True
print(isinstance(reviewer, Mentor))  # True
print(lecturer.courses_attached)  # []
print(reviewer.courses_attached)  # []

# Проверка задания 2
print("\n" + "=" * 50)
print("Задание № 2. Атрибуты и взаимодействие классов")
print("=" * 50)
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'C++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(lecturer.grades)  # {'Python': [7]}

# Проверка задания 3
print("\n" + "=" * 50)
print("Задание № 3. Полиморфизм и магические методы")
print("=" * 50)

# Создаем объекты для проверки
best_student = Student('Ruoy', 'Eman', 'male')
best_student.courses_in_progress += ['Python', 'Git']
best_student.finished_courses += ['Введение в программирование']
best_student.grades['Python'] = [9, 10, 10]

cool_reviewer = Reviewer('Some', 'Buddy')
cool_reviewer.courses_attached += ['Python']
cool_reviewer.rate_hw(best_student, 'Python', 9)

cool_lecturer = Lecturer('Jane', 'Doe')
cool_lecturer.courses_attached += ['Python']

best_student.rate_lecture(cool_lecturer, 'Python', 10)
best_student.rate_lecture(cool_lecturer, 'Python', 9)

print(cool_reviewer)
print("\n" + "-" * 30)
print(cool_lecturer)
print("\n" + "-" * 30)
print(best_student)

# Проверка сравнения
print("\n" + "=" * 50)
print("Проверка сравнения объектов")
print("=" * 50)

student1 = Student('Иван', 'Иванов', 'male')
student1.courses_in_progress += ['Python']
student1.grades['Python'] = [8, 9, 10]

student2 = Student('Петр', 'Петров', 'male')
student2.courses_in_progress += ['Python']
student2.grades['Python'] = [7, 8, 9]

print(f"Студент 1 средний балл: {student1.calculate_average_grade():.1f}")
print(f"Студент 2 средний балл: {student2.calculate_average_grade():.1f}")
print(f"student1 > student2: {student1 > student2}")
print(f"student1 < student2: {student1 < student2}")
print(f"student1 == student2: {student1 == student2}")

lecturer1 = Lecturer('Анна', 'Смирнова')
lecturer1.courses_attached += ['Python']
lecturer1.grades['Python'] = [9, 10, 9]

lecturer2 = Lecturer('Мария', 'Кузнецова')
lecturer2.courses_attached += ['Python']
lecturer2.grades['Python'] = [8, 9, 8]

print(f"\nЛектор 1 средний балл: {lecturer1.calculate_average_grade():.1f}")
print(f"Лектор 2 средний балл: {lecturer2.calculate_average_grade():.1f}")
print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")

# Проверка задания 4
print("\n" + "=" * 50)
print("Задание № 4. Полевые испытания")
print("=" * 50)

# Создаем по 2 экземпляра каждого класса
# Студенты
student1 = Student('Алексей', 'Петров', 'male')
student1.courses_in_progress += ['Python', 'Java']
student1.finished_courses += ['Введение в программирование']

student2 = Student('Елена', 'Сидорова', 'female')
student2.courses_in_progress += ['Python', 'Git']
student2.finished_courses += ['Основы программирования']

# Лекторы
lecturer1 = Lecturer('Сергей', 'Васильев')
lecturer1.courses_attached += ['Python', 'Java']

lecturer2 = Lecturer('Ольга', 'Николаева')
lecturer2.courses_attached += ['Python', 'Git']

# Проверяющие
reviewer1 = Reviewer('Дмитрий', 'Козлов')
reviewer1.courses_attached += ['Python', 'Java']

reviewer2 = Reviewer('Наталья', 'Морозова')
reviewer2.courses_attached += ['Python', 'Git']

# Выставляем оценки студентам
reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student1, 'Java', 8)

reviewer2.rate_hw(student2, 'Python', 7)
reviewer2.rate_hw(student2, 'Python', 9)
reviewer2.rate_hw(student2, 'Git', 8)

# Студенты оценивают лекции
student1.rate_lecture(lecturer1, 'Python', 10)
student1.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer1, 'Java', 8)

student2.rate_lecture(lecturer2, 'Python', 9)
student2.rate_lecture(lecturer2, 'Python', 8)
student2.rate_lecture(lecturer2, 'Git', 9)

# Выводим информацию о всех созданных объектах
print("Информация о студентах:")
print("-" * 30)
print(student1)
print("\n" + "-" * 30)
print(student2)

print("\nИнформация о лекторах:")
print("-" * 30)
print(lecturer1)
print("\n" + "-" * 30)
print(lecturer2)

print("\nИнформация о проверяющих:")
print("-" * 30)
print(reviewer1)
print("\n" + "-" * 30)
print(reviewer2)

# Используем функции для подсчета средних оценок
print("\n" + "=" * 50)
print("Расчет средних оценок по курсам")
print("=" * 50)

students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

# Средняя оценка за домашние задания по курсу Python
avg_hw_python = calculate_average_hw_grade(students_list, 'Python')
print(f"Средняя оценка за домашние задания по курсу Python: {avg_hw_python:.1f}")

# Средняя оценка за лекции по курсу Python
avg_lecture_python = calculate_average_lecture_grade(lecturers_list, 'Python')
print(f"Средняя оценка за лекции по курсу Python: {avg_lecture_python:.1f}")

# Средняя оценка за домашние задания по курсу Java
avg_hw_java = calculate_average_hw_grade(students_list, 'Java')
print(f"Средняя оценка за домашние задания по курсу Java: {avg_hw_java:.1f}")

# Средняя оценка за лекции по курсу Git
avg_lecture_git = calculate_average_lecture_grade(lecturers_list, 'Git')
print(f"Средняя оценка за лекции по курсу Git: {avg_lecture_git:.1f}")