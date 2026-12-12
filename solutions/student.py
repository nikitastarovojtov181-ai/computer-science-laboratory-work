class Student:
    def __init__(self, name):
        self.name = name
        self.grades = {}

    def add_grade(self, subject, grade):
        if type(grade) is not int or grade < 2 or grade > 5:
            raise ValueError("Оценка должна быть от 2 до 5")
        if subject not in self.grades:
            self.grades[subject] = []
        self.grades[subject].append(grade)

    def average(self, subject=None):
        if subject is None:
            total = 0
            count = 0
            for grades_list in self.grades.values():
                total += sum(grades_list)
                count += len(grades_list)
            if count == 0:
                return 0
            return total / count

        if subject not in self.grades:
            raise KeyError("Нет оценок по этому предмету")
        return sum(self.grades[subject]) / len(self.grades[subject])

    def subjects(self):
        return sorted(self.grades.keys())

    def debts(self):
        result = []
        for subject in self.grades:
            if self.average(subject) < 3:
                result.append(subject)
        return sorted(result)

    def __lt__(self, other):
        return self.average() < other.average()

    def __repr__(self):
        return f"Student('{self.name}', {self.average():.2f})"


class Group:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add(self, student):
        if not isinstance(student, Student):
            raise TypeError("Нужен объект Student")
        if student.name in self:
            raise ValueError("Такой студент уже есть")
        self.students.append(student)

    def __len__(self):
        return len(self.students)

    def __contains__(self, name):
        for s in self.students:
            if s.name == name:
                return True
        return False

    def ranking(self):
        return sorted(self.students, key=lambda s: (-s.average(), s.name))

    def with_debts(self):
        result = []
        for s in self.students:
            if len(s.debts()) > 0:
                result.append(s.name)
        return sorted(result)


if __name__ == '__main__':
    a = Student("Аня")
    a.add_grade("матанализ", 5)
    a.add_grade("матанализ", 4)
    a.add_grade("информатика", 5)
    b = Student("Боря")
    b.add_grade("матанализ", 2)
    b.add_grade("информатика", 4)

    print(a.average())
    print(a.average("матанализ"))
    print(a.subjects())
    print(b.debts())
    print(b < a)

    g = Group("ИСиТ-1")
    g.add(a)
    g.add(b)
    print("Аня" in g)
    print(g.ranking())
    print(g.with_debts())