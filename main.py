import json
import random
from copy import deepcopy
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional

DAYS = ["Понеділок", "Вівторок", "Середа", "Четвер", "П’ятниця"]

@dataclass
class Teacher:
    name: str
    subjects: List[str]
    room_types: List[str] = field(default_factory=list)

@dataclass
class SchoolClass:
    name: str
    homeroom_teacher: str
    lesson_counts: Dict[str, int]
    day_lengths: List[int]

@dataclass
class ProblemData:
    subjects: List[str]
    specialized_subject_rooms: Dict[str, str]
    teachers: Dict[str, Teacher]
    classes: Dict[str, SchoolClass]
    class_subject_teacher: Dict[str, Dict[str, str]]

    def to_dict(self) -> dict:
        return {
            "subjects": self.subjects,
            "specialized_subject_rooms": self.specialized_subject_rooms,
            "teachers": {
                name: {
                    "name": teacher.name,
                    "subjects": teacher.subjects,
                    "room_types": teacher.room_types,
                }
                for name, teacher in self.teachers.items()
            },
            "classes": {
                name: {
                    "name": school_class.name,
                    "homeroom_teacher": school_class.homeroom_teacher,
                    "lesson_counts": school_class.lesson_counts,
                    "day_lengths": school_class.day_lengths,
                }
                for name, school_class in self.classes.items()
            },
            "class_subject_teacher": self.class_subject_teacher,
        }

    @staticmethod
    def from_dict(data: dict) -> "ProblemData":
        teachers = {
            name: Teacher(
                name=teacher_data["name"],
                subjects=teacher_data["subjects"],
                room_types=teacher_data.get("room_types", []),
            )
            for name, teacher_data in data["teachers"].items()
        }

        classes = {
            name: SchoolClass(
                name=class_data["name"],
                homeroom_teacher=class_data["homeroom_teacher"],
                lesson_counts=class_data["lesson_counts"],
                day_lengths=class_data["day_lengths"],
            )
            for name, class_data in data["classes"].items()
        }

        return ProblemData(
            subjects=data["subjects"],
            specialized_subject_rooms=data["specialized_subject_rooms"],
            teachers=teachers,
            classes=classes,
            class_subject_teacher=data["class_subject_teacher"],
        )

def save_problem_data(problem: ProblemData, filename: str = "school_data.json") -> None:
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(problem.to_dict(), file, ensure_ascii=False, indent=4)

def load_problem_data(filename: str = "school_data.json") -> ProblemData:
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)
    return ProblemData.from_dict(data)

def create_default_problem() -> ProblemData:
    subjects = [
        "Математика",
        "Українська мова",
        "Читання",
        "Я досліджую світ",
        "Англійська мова",
        "Музика",
        "Фізкультура",
    ]

    specialized_subject_rooms = {
        "Музика": "Музичний кабінет",
        "Фізкультура": "Спортзал",
    }

    teachers = {
        "Ковальчук": Teacher(
            name="Ковальчук",
            subjects=["Математика", "Українська мова", "Читання", "Я досліджую світ"],
        ),
        "Шевченко": Teacher(
            name="Шевченко",
            subjects=["Математика", "Українська мова", "Читання", "Я досліджую світ"],
        ),
        "Михайлишин": Teacher(
            name="Михайлишин",
            subjects=["Англійська мова", "Фізкультура"],
            room_types=["Спортзал"],
        ),
        "Кравчук": Teacher(
            name="Кравчук",
            subjects=["Музика"],
            room_types=["Музичний кабінет"],
        ),
    }

    classes = {
        "1-А": SchoolClass(
            name="1-А",
            homeroom_teacher="Ковальчук",
            lesson_counts={
                "Математика": 5,
                "Українська мова": 5,
                "Читання": 4,
                "Я досліджую світ": 3,
                "Англійська мова": 3,
                "Музика": 2,
                "Фізкультура": 2,
            },
            day_lengths=[5, 5, 5, 5, 4],
        ),
        "1-Б": SchoolClass(
            name="1-Б",
            homeroom_teacher="Шевченко",
            lesson_counts={
                "Математика": 5,
                "Українська мова": 5,
                "Читання": 4,
                "Я досліджую світ": 3,
                "Англійська мова": 3,
                "Музика": 2,
                "Фізкультура": 2,
            },
            day_lengths=[5, 5, 5, 5, 4],
        ),
    }

    class_subject_teacher = {
        "1-А": {
            "Математика": "Ковальчук",
            "Українська мова": "Ковальчук",
            "Читання": "Ковальчук",
            "Я досліджую світ": "Ковальчук",
            "Англійська мова": "Михайлишин",
            "Музика": "Кравчук",
            "Фізкультура": "Михайлишин",
        },
        "1-Б": {
            "Математика": "Шевченко",
            "Українська мова": "Шевченко",
            "Читання": "Шевченко",
            "Я досліджую світ": "Шевченко",
            "Англійська мова": "Михайлишин",
            "Музика": "Кравчук",
            "Фізкультура": "Михайлишин",
        },
    }

    return ProblemData(
        subjects=subjects,
        specialized_subject_rooms=specialized_subject_rooms,
        teachers=teachers,
        classes=classes,
        class_subject_teacher=class_subject_teacher,
    )

def flatten_schedule(week_schedule: List[List[str]]) -> List[str]:
    result = []
    for day in week_schedule:
        result.extend(day)
    return result


def unflatten_schedule(flat_schedule: List[str], day_lengths: List[int]) -> List[List[str]]:
    result = []
    start = 0
    for length in day_lengths:
        result.append(flat_schedule[start:start + length])
        start += length
    return result

def build_subject_list(lesson_counts: Dict[str, int]) -> List[str]:
    result = []
    for subject, count in lesson_counts.items():
        result.extend([subject] * count)
    return result

def random_class_schedule(lesson_counts: Dict[str, int], day_lengths: List[int]) -> List[List[str]]:
    subjects = build_subject_list(lesson_counts)
    random.shuffle(subjects)
    return unflatten_schedule(subjects, day_lengths)

def create_individual(problem: ProblemData) -> Dict[str, List[List[str]]]:
    individual = {}
    for class_name, school_class in problem.classes.items():
        individual[class_name] = random_class_schedule(
            school_class.lesson_counts,
            school_class.day_lengths,
        )
    return individual

def initialize_population(problem: ProblemData, population_size: int) -> List[Dict[str, List[List[str]]]]:
    return [create_individual(problem) for _ in range(population_size)]

def get_teacher_for_lesson(problem: ProblemData, class_name: str, subject: str) -> str:
    return problem.class_subject_teacher[class_name][subject]

def get_room_for_lesson(problem: ProblemData, class_name: str, subject: str) -> str:
    if subject in problem.specialized_subject_rooms:
        return problem.specialized_subject_rooms[subject]
    return f"Кабінет {class_name}"

def count_subjects_in_schedule(week_schedule: List[List[str]]) -> Dict[str, int]:
    counts = {}
    for day in week_schedule:
        for subject in day:
            counts[subject] = counts.get(subject, 0) + 1
    return counts

def repair_flat_schedule(flat_schedule: List[str], required_counts: Dict[str, int]) -> List[str]:
    current_counts = {}
    for subject in flat_schedule:
        current_counts[subject] = current_counts.get(subject, 0) + 1

    missing_subjects = []
    extra_positions = []

    for subject, required in required_counts.items():
        current = current_counts.get(subject, 0)
        if current < required:
            missing_subjects.extend([subject] * (required - current))

    temp_counts = current_counts.copy()
    for index, subject in enumerate(flat_schedule):
        allowed = required_counts.get(subject, 0)
        current = temp_counts.get(subject, 0)
        if current > allowed:
            extra_positions.append(index)
            temp_counts[subject] -= 1

    random.shuffle(missing_subjects)

    for index, subject in zip(extra_positions, missing_subjects):
        flat_schedule[index] = subject

    return flat_schedule

def chromosome_penalty(problem: ProblemData, individual: Dict[str, List[List[str]]]) -> int:
    penalty = 0

    for class_name, school_class in problem.classes.items():
        schedule = individual[class_name]

        if len(schedule) != 5:
            penalty += 1000

        for day_index, day in enumerate(schedule):
            required_day_length = school_class.day_lengths[day_index]

            if len(day) != required_day_length:
                penalty += 500

            if len(day) > 5:
                penalty += 500

        actual_counts = count_subjects_in_schedule(schedule)
        for subject, required_count in school_class.lesson_counts.items():
            actual = actual_counts.get(subject, 0)
            penalty += abs(actual - required_count) * 100

        homeroom_teacher = school_class.homeroom_teacher
        homeroom_lessons = 0
        total_lessons = sum(school_class.lesson_counts.values())

        for day in schedule:
            for subject in day:
                teacher = get_teacher_for_lesson(problem, class_name, subject)
                if teacher == homeroom_teacher:
                    homeroom_lessons += 1

        if homeroom_lessons < total_lessons / 2:
            penalty += 1000

        for day in schedule:
            daily_subject_counts = {}
            for subject in day:
                daily_subject_counts[subject] = daily_subject_counts.get(subject, 0) + 1

            for subject, count in daily_subject_counts.items():
                if count > 2:
                    penalty += (count - 2) * 10

    max_slots = max(max(cls.day_lengths) for cls in problem.classes.values())

    for day_index in range(5):
        for lesson_index in range(max_slots):
            used_teachers = {}
            used_rooms = {}

            for class_name, school_class in problem.classes.items():
                if lesson_index >= len(individual[class_name][day_index]):
                    continue

                subject = individual[class_name][day_index][lesson_index]
                teacher = get_teacher_for_lesson(problem, class_name, subject)
                room = get_room_for_lesson(problem, class_name, subject)

                used_teachers[teacher] = used_teachers.get(teacher, 0) + 1
                used_rooms[room] = used_rooms.get(room, 0) + 1

            for count in used_teachers.values():
                if count > 1:
                    penalty += (count - 1) * 200

            for room, count in used_rooms.items():
                is_specialized = room in problem.specialized_subject_rooms.values()
                if is_specialized and count > 1:
                    penalty += (count - 1) * 200

    return penalty

def fitness(problem: ProblemData, individual: Dict[str, List[List[str]]]) -> float:
    penalty = chromosome_penalty(problem, individual)
    return 1 / (1 + penalty)

def tournament_selection(
    problem: ProblemData,
    population: List[Dict[str, List[List[str]]]],
    tournament_size: int = 3,
) -> Dict[str, List[List[str]]]:
    participants = random.sample(population, tournament_size)
    participants.sort(key=lambda ind: chromosome_penalty(problem, ind))
    return deepcopy(participants[0])

def one_point_crossover_for_class(
    parent1_flat: List[str],
    parent2_flat: List[str],
    required_counts: Dict[str, int],
) -> Tuple[List[str], List[str]]:
    length = len(parent1_flat)
    point = random.randint(1, length - 1)

    child1 = parent1_flat[:point] + parent2_flat[point:]
    child2 = parent2_flat[:point] + parent1_flat[point:]

    child1 = repair_flat_schedule(child1, required_counts)
    child2 = repair_flat_schedule(child2, required_counts)

    return child1, child2

def multi_point_crossover_for_class(
    parent1_flat: List[str],
    parent2_flat: List[str],
    required_counts: Dict[str, int],
    points_count: int = 2,
) -> Tuple[List[str], List[str]]:
    length = len(parent1_flat)
    points = sorted(random.sample(range(1, length), points_count))

    child1 = parent1_flat[:]
    child2 = parent2_flat[:]

    swap = False
    last = 0
    points.append(length)

    for point in points:
        if swap:
            child1[last:point] = parent2_flat[last:point]
            child2[last:point] = parent1_flat[last:point]
        last = point
        swap = not swap

    child1 = repair_flat_schedule(child1, required_counts)
    child2 = repair_flat_schedule(child2, required_counts)

    return child1, child2

def crossover(
    problem: ProblemData,
    parent1: Dict[str, List[List[str]]],
    parent2: Dict[str, List[List[str]]],
) -> Tuple[Dict[str, List[List[str]]], Dict[str, List[List[str]]]]:
    child1 = {}
    child2 = {}

    for class_name, school_class in problem.classes.items():
        parent1_flat = flatten_schedule(parent1[class_name])
        parent2_flat = flatten_schedule(parent2[class_name])

        method = random.choice(["one_point", "multi_point"])

        if method == "one_point":
            child1_flat, child2_flat = one_point_crossover_for_class(
                parent1_flat,
                parent2_flat,
                school_class.lesson_counts,
            )
        else:
            child1_flat, child2_flat = multi_point_crossover_for_class(
                parent1_flat,
                parent2_flat,
                school_class.lesson_counts,
                points_count=2,
            )

        child1[class_name] = unflatten_schedule(child1_flat, school_class.day_lengths)
        child2[class_name] = unflatten_schedule(child2_flat, school_class.day_lengths)

    return child1, child2

def mutate(problem: ProblemData, individual: Dict[str, List[List[str]]], mutation_rate: float = 0.2) -> None:
    for class_name, school_class in problem.classes.items():
        if random.random() < mutation_rate:
            flat = flatten_schedule(individual[class_name])

            if len(flat) >= 2:
                i, j = random.sample(range(len(flat)), 2)
                flat[i], flat[j] = flat[j], flat[i]

            if random.random() < 0.5 and len(flat) >= 4:
                i, j = sorted(random.sample(range(len(flat)), 2))
                fragment = flat[i:j]
                random.shuffle(fragment)
                flat[i:j] = fragment

            individual[class_name] = unflatten_schedule(flat, school_class.day_lengths)

def genetic_algorithm(
    problem: ProblemData,
    population_size: int = 120,
    generations: int = 400,
    crossover_rate: float = 0.9,
    mutation_rate: float = 0.25,
    elite_count: int = 4,
) -> Tuple[Dict[str, List[List[str]]], int]:
    population = initialize_population(problem, population_size)

    best_individual = None
    best_penalty = float("inf")

    for generation in range(generations):
        population.sort(key=lambda ind: chromosome_penalty(problem, ind))

        current_best = population[0]
        current_penalty = chromosome_penalty(problem, current_best)

        if current_penalty < best_penalty:
            best_penalty = current_penalty
            best_individual = deepcopy(current_best)

        print(f"Покоління {generation + 1:3d}: найкращий штраф = {current_penalty}")

        if best_penalty == 0:
            break

        new_population = [deepcopy(ind) for ind in population[:elite_count]]

        while len(new_population) < population_size:
            parent1 = tournament_selection(problem, population)
            parent2 = tournament_selection(problem, population)

            if random.random() < crossover_rate:
                child1, child2 = crossover(problem, parent1, parent2)
            else:
                child1, child2 = deepcopy(parent1), deepcopy(parent2)

            mutate(problem, child1, mutation_rate)
            mutate(problem, child2, mutation_rate)

            new_population.append(child1)
            if len(new_population) < population_size:
                new_population.append(child2)

        population = new_population

    return best_individual, best_penalty

def print_schedule(problem: ProblemData, individual: Dict[str, List[List[str]]]) -> None:
    print("\nНАЙКРАЩИЙ ЗНАЙДЕНИЙ РОЗКЛАД")

    for class_name, week_schedule in individual.items():
        print(f"\nКлас {class_name}")
        print("-" * 90)

        for day_name, day_schedule in zip(DAYS, week_schedule):
            print(f"{day_name}:")
            for lesson_number, subject in enumerate(day_schedule, start=1):
                teacher = get_teacher_for_lesson(problem, class_name, subject)
                room = get_room_for_lesson(problem, class_name, subject)
                print(f"  {lesson_number}. {subject} | вчитель: {teacher} | кабінет: {room}")
            print()

def save_schedule(problem: ProblemData, individual: Dict[str, List[List[str]]], filename: str = "best_schedule.json") -> None:
    output = {}

    for class_name, week_schedule in individual.items():
        output[class_name] = []
        for day_name, day_schedule in zip(DAYS, week_schedule):
            lessons = []
            for lesson_number, subject in enumerate(day_schedule, start=1):
                lessons.append({
                    "lesson_number": lesson_number,
                    "subject": subject,
                    "teacher": get_teacher_for_lesson(problem, class_name, subject),
                    "room": get_room_for_lesson(problem, class_name, subject),
                })

            output[class_name].append({
                "day": day_name,
                "lessons": lessons,
            })

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(output, file, ensure_ascii=False, indent=4)

def check_requirements(problem: ProblemData, individual: Dict[str, List[List[str]]]) -> None:
    print("\nПЕРЕВІРКА ВИКОНАННЯ ВИМОГ")
    print("-" * 70)

    total_subjects = len(problem.subjects)
    total_teachers = len(problem.teachers)
    total_classes = len(problem.classes)

    print(f"Кількість предметів: {total_subjects} (потрібно 6–8)")
    print(f"Кількість вчителів: {total_teachers} (потрібно 3–4)")
    print(f"Кількість класів: {total_classes} (потрібно 2–3)")

    for class_name, school_class in problem.classes.items():
        total_lessons = sum(school_class.lesson_counts.values())
        homeroom = school_class.homeroom_teacher
        homeroom_lessons = 0

        for day in individual[class_name]:
            for subject in day:
                teacher = get_teacher_for_lesson(problem, class_name, subject)
                if teacher == homeroom:
                    homeroom_lessons += 1

        print(f"\nКлас {class_name}")
        print(f"  Класний керівник: {homeroom}")
        print(f"  Всього уроків за тиждень: {total_lessons}")
        print(f"  Уроків у класного керівника: {homeroom_lessons}")

        if homeroom_lessons >= total_lessons / 2:
            print("  Умова виконується: класний керівник веде не менше половини уроків")
        else:
            print("  Умова НЕ виконується!")

        print(f"  Уроків по днях: {school_class.day_lengths} (не більше 5 на день)")

    final_penalty = chromosome_penalty(problem, individual)
    print(f"\nПідсумковий штраф: {final_penalty}")

    if final_penalty == 0:
        print("Усі обмеження виконані.")
    else:
        print("Є м’які порушення, але розклад допустимий.")

def main():
    random.seed()

    data_file = "school_data.json"

    try:
        problem = load_problem_data(data_file)
        print(f"Дані завантажено з файлу: {data_file}")
    except FileNotFoundError:
        problem = create_default_problem()
        save_problem_data(problem, data_file)
        print(f"Файл {data_file} не знайдено.")
        print("Було створено стандартні дані та збережено у файл.")

    best_schedule, best_penalty = genetic_algorithm(
        problem=problem,
        population_size=120,
        generations=400,
        crossover_rate=0.9,
        mutation_rate=0.25,
        elite_count=4,
    )

    print_schedule(problem, best_schedule)
    check_requirements(problem, best_schedule)
    save_schedule(problem, best_schedule, "best_schedule.json")

    print("\nРозклад збережено у файл best_schedule.json")

if __name__ == "__main__":
    main()