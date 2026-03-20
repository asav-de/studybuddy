import json
from pathlib import Path
# Task 8.1 # Task 8.1 # Task 8.1
print("# Task 8.1 # Task 8.1 # Task 8.1")


with open("notes.txt", "r", encoding="utf-8") as f:
    lines: list[str] = f.readlines()
    
    no_empty: list = []
# подготавливаем список без пустых строк для enumerate тк нежелательно для нас
# нумерует пустые строки если таковы есть а они есть
    for line in lines:
        clean_line: str = line.strip()
        if clean_line:
            no_empty.append(clean_line)
    
    for number, line in enumerate(no_empty, start=1):
        if line.strip():
            print(f"{number}. {line}")
            
# Task 8.2 # Task 8.2 # Task 8.2
print("# Task 8.2 # Task 8.2 # Task 8.2")

person: dict[str, any] = {
    "name": "Iwo",
    "surname": "Bobul",
    "age": 55
}

with open("person.json", "w", encoding="utf-8") as f:
    json.dump(person, f, ensure_ascii=False, indent=2)
    
with open("person.json", "r", encoding="utf-8") as f:
    person_data: dict = json.load(f)

# printing for list[any]
def any_print(files: list[any]) -> None:
    for file in files:
        for key in file:
            print(f"{key}: {file[key]}")

# printing for list[str]           
def list_print(file: list[str]) -> None:
    for key in file.keys():
        print(f"{key}: {file[key]}")

list_print(person_data)

# Task 8.3 # Task 8.3 # Task 8.3
print("# Task 8.3 # Task 8.3 # Task 8.3")

def save_list(items: list[any], filename: str) -> None:
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)

def load_list(filename: str) -> list[any]:
    with open(filename, "r", encoding="utf-8") as f:
        filename: dict = json.load(f)
    return filename

cards: list[dict] = [
    {"id": 1, "front": "I will get back to you", "back": "Я вернусь к тебе", "attempts": 3, "correct": 2},
    {"id": 2, "front": "Let me know", "back": "Дай мне знать", "attempts": 5, "correct": 4},
    {"id": 3, "front": "Keep in mind", "back": "Имей в виду", "attempts": 0, "correct": 0},
]


save_list(cards, "cards.json")

list_print(load_list("person.json"))

any_print(load_list("cards.json"))

# Task 8.4 # Task 8.4 # Task 8.4
print("# Task 8.4 # Task 8.4 # Task 8.4")


def data_path_check(filename: str) -> Path:
    data_path: Path = Path(filename)
    if data_path.exists():
        print("The file exists")
    else:
        print("File not found - let's create it")
        with open(filename, "x", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=2)
    return data_path


my_notes: Path = data_path_check("notes.json")

print(my_notes.absolute())
print(my_notes.stat().st_size)
print(my_notes.suffix)


