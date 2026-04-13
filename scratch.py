import json
from pathlib import Path
class EmptyInputError(Exception):
    pass
# Task 11.1 # Task 11.1 # Task 11.1


def safe_divide(a: float, b: float) -> float | None:
    try:
        return a / b
    except ZeroDivisionError:
        print("Division by Zero")

nums: list[float] = []

for i in range(2):
    nums.append(float(input(f"enter {i + 1} items \n").strip()))

a, b = nums
result: float | None = safe_divide(a, b)
print(result)

def read_json_file(path: str) -> dict | None:
    data_path: Path = Path(path)
    try:
        with data_path.open("r", encoding="utf-8") as f:
            raw_data: dict[str, object] = json.load(f)
            return raw_data
    except FileNotFoundError:
        print(f"file {data_path} not found")
        return None
    except json.JSONDecodeError:
        print(f"file {data_path} is corrupted")
        return None

print(read_json_file("/home/andrii/studybuddy-project/data.json"))

def ask_number(value: str) -> int:
    while True:
        try:
            return int(input(value))
        except ValueError:
            print("incorrect input")
            
print(ask_number("enter a value \n"))


def require_input(value: str) -> str:
    if not value.strip():
        raise EmptyInputError()
    return value

try:
    users_input: str = require_input(input("enter the text \n"))
    print(users_input)
except EmptyInputError:
    print("empty input")

def get_int_input(prompt: str, min_val: int = 1, max_val: int = 9) -> int:
    