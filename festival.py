import json
import os

DATA_FILE = "festival_data.json"

NOMINATIONS = {
    "1": "Вокал",
    "2": "Хореография",
    "3": "Театральное искусство",
    "4": "Оригинальный жанр"
}


def load_data():
    """Загрузка данных из JSON-файла."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_data(data):
    """Сохранение данных в JSON-файла."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def add_entry(data):
    """Регистрация нового участника и номера."""
    print("\n--- Регистрация новой заявки ---")
    participant = input("Введите ФИО участника или название коллектива: ").strip()
    faculty = input("Введите факультет и группу: ").strip()
    
    print("Выберите номинацию:")
    for key, name in NOMINATIONS.items():
        print(f"  {key}. {name}")
    nom_choice = input("Номер номинации: ").strip()
    nomination = NOMINATIONS.get(nom_choice, "Другое")
    
    title = input("Введите название номера: ").strip()
    
    new_id = max([item["id"] for item in data], default=0) + 1
    entry = {
        "id": new_id,
        "participant": participant,
        "faculty": faculty,
        "nomination": nomination,
        "title": title,
        "score": 0.0
    }
    data.append(entry)
    save_data(data)
    print(f"Заявка №{new_id} успешно добавлена!")


def show_program(data, filter_nomination=None):
    """Вывод списка номеров (программы фестиваля)."""
    print("\n--- Программа фестиваля ---")
    filtered = [
        item for item in data 
        if not filter_nomination or item["nomination"] == filter_nomination
    ]
    
    if not filtered:
        print("Заявок пока нет.")
        return

    print(f"{'ID':<4} | {'Участник':<25} | {'Факультет':<12} | {'Номинация':<22} | {'Название номера':<25} | {'Балл':<5}")
    print("-" * 105)
    for item in filtered:
        print(f"{item['id']:<4} | {item['participant']:<25} | {item['faculty']:<12} | "
              f"{item['nomination']:<22} | {item['title']:<25} | {item['score']:<5}")


def set_score(data):
    """Выставление оценки жюри."""
    show_program(data)
    if not data:
        return
    try:
        entry_id = int(input("\nВведите ID номера для выставления оценки: "))
        for item in data:
            if item["id"] == entry_id:
                score = float(input(f"Введите итоговый балл для «{item['title']}» (от 0 до 10): "))
                if 0 <= score <= 10:
                    item["score"] = round(score, 2)
                    save_data(data)
                    print("Оценка сохранена!")
                else:
                    print("Ошибка: балл должен быть в диапазоне от 0 до 10.")
                return
        print("Заявка с указанным ID не найдена.")
    except ValueError:
        print("Ошибка ввода: необходимо ввести число.")


def show_results(data):
    """Подведение итогов по номинациям."""
    print("\n=== ИТОГИ ФЕСТИВАЛЯ ===")
    if not data:
        print("Нет данных для подведения итогов.")
        return

    for nom_name in NOMINATIONS.values():
        nom_entries = [item for item in data if item["nomination"] == nom_name]
        if nom_entries:
            print(f"\nНоминация: {nom_name}")
            sorted_entries = sorted(nom_entries, key=lambda x: x["score"], reverse=True)
            for rank, item in enumerate(sorted_entries, start=1):
                print(f"  {rank} место: {item['participant']} ({item['faculty']}) — «{item['title']}» | Балл: {item['score']}")


def main():
    data = load_data()
    while True:
        print("\n=== ИНФОРМАЦИОННАЯ СИСТЕМА ФЕСТИВАЛЯ ===")
        print("1. Подать заявку (добавить участника)")
        print("2. Показать общую программу выступлений")
        print("3. Показать программу по номинации")
        print("4. Выставить оценку жюри")
        print("5. Подвести итоги и показать победителей")
        print("0. Выход")
        
        choice = input("Выберите действие: ").strip()
        
        if choice == "1":
            add_entry(data)
        elif choice == "2":
            show_program(data)
        elif choice == "3":
            for key, name in NOMINATIONS.items():
                print(f"  {key}. {name}")
            nom_choice = input("Выберите номер номинации: ").strip()
            show_program(data, NOMINATIONS.get(nom_choice))
        elif choice == "4":
            set_score(data)
        elif choice == "5":
            show_results(data)
        elif choice == "0":
            print("Работа программы завершена.")
            break
        else:
            print("Неверный пункт меню. Попробуйте снова.")


if __name__ == "__main__":
    main()