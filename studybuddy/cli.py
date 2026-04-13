import re
from . import models

h_width: int = 88//2
BORDER_CORNER: str = "$"
BORDER_H_L: str = "<"
BORDER_H_R: str = ">"
BORDER_V: str = "^"


SIGN: str = " StudyBuddy CLI"
PROGRAM_DESCRIPTION: str = "Practice English words with flashcards. Add cards, review them, and track your progress."


MENU_ITEMS: tuple[str, ...] = (
    "1. Add card",
    "2. List cards",
    "3. Train",
    "4. Stats",
    "5. Diary",
    "6. Export diary",
    "7. Exit",
)

# Variables for the card table
all_width: int = 88
horizontal_frame: str = "-" * 90
phrase: str = "phrase"
translate: str = "translate"
correct: str = "correct"
width_id: int = 5
width_en: int = 35
width_ru: int = 30


def max_id(cards: list[models.Card]) -> int:
    """build id for a new card"""
    return max((card.id for card in cards), default=0) + 1

def require_input(value: str) -> str:
    if not value.strip():
        raise models.EmptyInputError()
    return value


def add_card(cards: list[models.Card]) -> None:
    """adding new card for list"""
    while True:
        try:
            front: str = require_input(input("Enter a phrase for English \n")).strip()
            back: str = require_input(input("How do you spell that for ru \n")).strip()
            break
        except models.EmptyInputError:
            print("\nInput must not be empty !!!")
            continue
    id_card: int = max_id(cards)
    new_card: models.Card = models.Card(
        id= id_card,
        front= front,
        back= back,
        added_at= "2026-01-01",
        source= "",
        stats= models.CardStats (
            attempts= 0,
            correct= 0,
            last_seen= None
        )
    )
    cards.append(new_card)
    print(f"Card was added. {len(cards)} cards in total")
    

def list_cards(cards: list[models.Card]) -> None:
    """displays all existing cards"""
    if not cards:
        print("There are no cards yet. Add the first one!")
    else:
        table: str = f"""
                    {horizontal_frame}
                    |  #  | {phrase:^{width_en}} | {translate:^{width_ru}} |  {correct}  |
                    {horizontal_frame}"""
        print(table)
        for i, card in enumerate(cards, start=1):
            en: str = card.front
            ru: str = card.back
            stat: str = f"{card.stats.correct}/{card.stats.attempts}"
            all_info: str = f"""
                    |{i:^{width_id}}| {en:<{width_en}} | {ru:<{width_ru}} |    {stat}    |"""
            print(all_info)
        print(f"                    {horizontal_frame}")


def show_banner() -> None:
    """Shows banner on startup"""
    banner: str = f"""
                    {BORDER_CORNER}{BORDER_H_L*h_width}{BORDER_H_R*h_width}{BORDER_CORNER}
                    {BORDER_V}{SIGN:^{all_width}}{BORDER_V}
                    {BORDER_CORNER}{BORDER_H_L*h_width}{BORDER_H_R*h_width}{BORDER_CORNER}"""
    print(f"{banner}\n{PROGRAM_DESCRIPTION:^130}")


def show_menu() -> None:
    """Show menu bar"""
    cli: str = f""" 
                    {BORDER_CORNER}{BORDER_H_L*h_width}{BORDER_H_R*h_width}{BORDER_CORNER}
                    {BORDER_V}{' ' * all_width}{BORDER_V}
                    {BORDER_V}{MENU_ITEMS[0]:^{all_width}}{BORDER_V}
                    {BORDER_V}{MENU_ITEMS[1]:^{all_width}}{BORDER_V}
                    {BORDER_V}{MENU_ITEMS[2]:^{all_width}}{BORDER_V}
                    {BORDER_V}{MENU_ITEMS[3]:^{all_width}}{BORDER_V}
                    {BORDER_V}{MENU_ITEMS[4]:^{all_width}}{BORDER_V}
                    {BORDER_V}{MENU_ITEMS[5]:^{all_width}}{BORDER_V}
                    {BORDER_V}{MENU_ITEMS[6]:^{all_width}}{BORDER_V}
                    {BORDER_V}{BORDER_V:>{all_width+1}}
                    {BORDER_CORNER}{BORDER_H_L*h_width}{BORDER_H_R*h_width}{BORDER_CORNER}"""
    print(cli)


def check_input(user_input: str,) -> bool:
    """Accepts user input and performs validation"""
    flag: bool = True
    # Check for ""
    if not user_input or re.fullmatch(r'[^\w\s]+', user_input):
        print("Select one of the menu items:", MENU_ITEMS)
        flag = False
    # If the input contains only numeric values, check the menu range.
    if user_input.isdigit():
        all_input: int = int(user_input)
        if (all_input < 1 or all_input > 7):
            print("Select one of the menu items:", MENU_ITEMS)
            flag = False
    return flag

def get_choice(prompt: str, valid: tuple[str, ...]) -> str:
    """Check users menu input"""
    while True:
        user_input: str = input(prompt).strip().lower().replace(".", "").replace(" ", "")
        # check for empty input
        if not check_input(user_input):
            continue
        for item in valid:
            # 3train == user_input
            lower_no_space_item: str = item.lower().replace(".", "").replace(" ", "").strip()
            # 3 or train == user_input
            parts_item: list[str] = item.lower().split()
            # 3t == user_input
            if (lower_no_space_item.startswith(user_input) or
                    user_input in parts_item or
                    user_input == lower_no_space_item):
                return item
        print("Select one of the menu items:", MENU_ITEMS)