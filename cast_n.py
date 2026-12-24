from colorama import init, Fore, Back, Style
init(autoreset=True)
class UniversityError(Exception):
    """
    Базовое исключение для ошибок университета.
    """
    pass

class GroupFullError(UniversityError):
    """
    Исключение, возникающее при попытке записи студента на курс, если группа уже набрана.
    """
    def __init__(self, course_name: str, max_capacity: int):
        self.course_name = course_name
        self.max_capacity = max_capacity
        message = f"Не удалось записаться на курс '{course_name}': группа уже набрана (лимит мест: {max_capacity})."
        super().__init__(message)

class PrerequissingError(UniversityError):
    """
    Исключение, возникающее при попытке записи студента на курс, если не сдан обязательный предмет.   
    """
    def __init__(self, student_name: str, required_course: str):
        self.student_name = student_name
        self.required_course = required_course
        message = f"Не удалось записаться студента {student_name}: так как не сдан обязательный предмет: {required_course}"
        super().__init__(message)


def enroll_student(
    student_name: str,
    course_name: str,
    current_enrolled: int,
    max_capacity: int,
    has_prereq: bool,
) -> str:

    if current_enrolled >= max_capacity:
        raise GroupFullError(course_name, max_capacity)

    if not has_prereq:
        if course_name == "Машинное обучение":
            required_course = "Линейная алгебра"
        elif course_name == "Python для начинающих":
            required_course = None
        else:
            required_course = "неизвестный обязательный курс"

        if required_course is not None:
            raise PrerequissingError(student_name, required_course)

    return f"Студент '{student_name}' успешно записан на курс '{course_name}'."

def run_demo():
    print(Fore.BLUE + Back.WHITE + "=== Демонстрация сценариев записи на элективы ===" + Style.RESET_ALL + "\n")

    # Сценарий 1: Успешная запись
    print(Fore.BLUE + "Сценарий 1: Успешная запись студента." + Style.RESET_ALL)
    try:
        result = enroll_student(
            student_name="Анна Иванова",
            course_name="Веб-разработка",
            current_enrolled=15,
            max_capacity=30,
            has_prereq=True,
        )
        print(result)
    except UniversityError as e:
        print(f"Ошибка: {e}")
    finally:
        print("-" * 60)

    # Сценарий 2: Группа набрана 
    print(Fore.BLUE +"\nСценарий 2: Попытка записаться на «Python для начинающих» (30/30 мест)." + Style.RESET_ALL  )
    try:
        result = enroll_student(
            student_name="Борис Петров",
            course_name="Python для начинающих",
            current_enrolled=30,
            max_capacity=30,
            has_prereq=True,  # Пререквизит сдан, но группа полна
        )
        print(result)
    except GroupFullError as e:
        # Извлекаем контекст из объекта исключения
        print(f"Ошибка записи: {e}")
        print(f"[Детали: курс '{e.course_name}', лимит: {e.max_capacity}]")
    except UniversityError as e:
        # Перехватываем другие возможные ошибки университета
        print(f"Неожиданная ошибка университета: {e}")
    finally:
        print(Fore.BLUE + "-" * 60 + Style.RESET_ALL)
        
    # Сценарий 3: Отсутствует пререквизит (PrerequisiteMissingError)
    print(Fore.BLUE + "\nСценарий 3: Попытка записаться на «Машинное обучение» без «Линейной алгебры»." + Style.RESET_ALL)
    try:
        result = enroll_student(
            student_name="Виктор Сидоров",
            course_name="Машинное обучение",
            current_enrolled=5,
            max_capacity=20,
            has_prereq=False,  # Пререквизит не сдан
        )
        print(result)
    except PrerequissingError as e:
        # Извлекаем контекст из объекта исключения
        print(f"Ошибка записи: {e}")
        print(f"[Детали: студент '{e.student_name}', требуется курс '{e.required_course}']")
    except UniversityError as e:
        print(f"Неожиданная ошибка университета: {e}")
    finally:
        print(Fore.BLUE + Back.WHITE + "-" * 60 + Style.RESET_ALL)
        
def parse_bool(value):
    value = value.strip().lower()
    if value == "true":
        return True
    elif value == "false":
        return False
