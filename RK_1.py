# используется для сортировки
from operator import itemgetter

class Teacher:
    """Преподаватель"""
    def __init__(self, id, fio, salary, course_id):
        self.id = id
        self.fio = fio
        self.salary = salary
        self.course_id = course_id

class Course:
    """Учебный курс"""
    def __init__(self, id, name):
        self.id = id
        self.name = name

class TeacherCourse:
    """
    'Преподаватели курса' для реализации
    связи многие-ко-многим
    """
    def __init__(self, course_id, teacher_id):
        self.course_id = course_id
        self.teacher_id = teacher_id

# Учебные курсы
courses = [
    Course(1, 'Математический анализ'),
    Course(2, 'Алгебра и геометрия'),
    Course(3, 'Программирование на Python'),
    Course(4, 'Архитектура компьютера'),
    Course(5, 'Английский язык'),
]

# Преподаватели
teachers = [
    Teacher(1, 'Иванов', 50000, 1),
    Teacher(2, 'Петров', 60000, 2),
    Teacher(3, 'Сидоров', 55000, 3),
    Teacher(4, 'Кузнецов', 65000, 3),
    Teacher(5, 'Александров', 45000, 4),
    Teacher(6, 'Николаев', 70000, 5),
]

# Связь многие-ко-многим
teachers_courses = [
    TeacherCourse(1, 1),
    TeacherCourse(2, 2),
    TeacherCourse(3, 3),
    TeacherCourse(3, 4),
    TeacherCourse(4, 5),
    TeacherCourse(5, 6),
    # Дополнительные связи для демонстрации
    TeacherCourse(1, 3),
    TeacherCourse(2, 4),
]

def main():
    """Основная функция"""
    
    # Соединение данных один-ко-многим
    one_to_many = [(t.fio, t.salary, c.name)
                   for c in courses
                   for t in teachers
                   if t.course_id == c.id]

    # Соединение данных многие-ко-многим
    many_to_many_temp = [(c.name, tc.course_id, tc.teacher_id)
                         for c in courses
                         for tc in teachers_courses
                         if c.id == tc.course_id]

    many_to_many = [(t.fio, t.salary, course_name)
                    for course_name, course_id, teacher_id in many_to_many_temp
                    for t in teachers if t.id == teacher_id]

    print('Задание 1')
    print('Список всех преподавателей, у которых фамилия заканчивается на "ов", и названия их курсов:')
    res_1 = [(fio, course_name) for fio, salary, course_name in one_to_many if fio.endswith('ов')]
    print(res_1)

    print('\nЗадание 2')
    print('Список курсов со средней зарплатой преподавателей, отсортированный по средней зарплате:')
    
    # Создаем словарь для хранения зарплат по курсам
    course_salaries = {}
    for fio, salary, course_name in one_to_many:
        if course_name not in course_salaries:
            course_salaries[course_name] = []
        course_salaries[course_name].append(salary)
    
    # Вычисляем среднюю зарплату для каждого курса
    res_2_unsorted = []
    for course_name, salaries in course_salaries.items():
        avg_salary = sum(salaries) / len(salaries)
        res_2_unsorted.append((course_name, avg_salary))
    
    # Сортировка по средней зарплате
    res_2 = sorted(res_2_unsorted, key=itemgetter(1))
    print(res_2)

    print('\nЗадание 3')
    print('Список всех курсов, у которых название начинается с буквы "А", и список преподающих на них преподавателей:')
    res_3 = {}
    
    # Перебираем все курсы
    for c in courses:
        if c.name.startswith('А'):
            # Список преподавателей курса (многие-ко-многим)
            course_teachers = list(filter(lambda i: i[2] == c.name, many_to_many))
            # Только ФИО преподавателей
            teachers_names = [fio for fio, salary, course_name in course_teachers]
            # Добавляем результат в словарь
            res_3[c.name] = teachers_names
    
    print(res_3)

if __name__ == '__main__':
    main()