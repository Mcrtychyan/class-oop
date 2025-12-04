class Course:
    def __init__(self, title, duration, description):
        self.title = title
        self.duration = duration
        self.description = description

    def get_info(self):
        pass

    def __str__(self):
        return self.get_info()


class ProgrammingCourse(Course):
    def __init__(self, title, duration, description, language, level):
        super().__init__(title, duration, description)
        self.language = language
        self.level = level

    def get_info(self):
        return f"Курс по программированию: {self.title} — Язык: {self.language} — Уровень: {self.level} — {self.duration} ч"


class DesignCourse(Course):
    def __init__(self, title, duration, description, software):
        super().__init__(title, duration, description)
        self.software = software

    def get_info(self):
        return f"Курс по дизайну: {self.title} — ПО: {self.software} — {self.duration} ч"


class Catalog:
    def __init__(self):
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)

    def show_all(self):
        for course in self.courses:
            print(course)

    def search(self, title):
        result = []
        for course in self.courses:
            if title.lower() in course.title.lower():
                result.append(course)
            return result

    def search_and_show(self, title):
        found_courses = self.search(title)
        if not found_courses:
            print (f"Курсы, содержащие '{title}', не найдены")
            return

        print(f"\nНайдено {len(found_courses)} курс(ов) по запросу '{title}':")
        for course in found_courses:
            print(f"  - {course}")


prog = ProgrammingCourse(
    title="Python с нуля",
    duration=20,
    description="Изучение основ языка Python",
    language="Python",
    level="beginner"
)

design = DesignCourse(
    title="Основы дизайна интерфейсов",
    duration=15,
    description="Базовые принципы UI/UX",
    software="Figma"
)

catalog = Catalog()

prog = ProgrammingCourse(
    title="Python с нуля",
    duration=20,
    description="Изучение основ языка Python",
    language="Python",
    level="beginner"
)

design = DesignCourse(
    title="Основы дизайна интерфейсов",
    duration=15,
    description="Базовые принципы UI/UX",
    software="Figma"
)

catalog.add_course(prog)
catalog.add_course(design)

print("Все курсы в каталоге:")
catalog.show_all()

print("\nПоиск курсов:")
catalog.search_and_show("Python")
catalog.search_and_show("Основы")