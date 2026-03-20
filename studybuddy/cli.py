import re

h_width: int = 88//2
corner: str = "$"
upright: str = "<"
upleft: str = ">"
site: str = "^"


sign: str = " StudyBuddy CLI"
paragraph_1: str = "1. Add card"
paragraph_2: str = "2. List cards"
paragraph_3: str = "3. Train"
paragraph_4: str = "4. Stats"
paragraph_5: str = "5. Diary"
paragraph_6: str = "6. Export diary"
paragraph_7: str = "7. Exit"

paragraph_list: tuple[str, ...] = (
    paragraph_1, paragraph_2, paragraph_3, 
    paragraph_4, paragraph_5, paragraph_6, 
    paragraph_7)

# Variables for the card table
all_width: int = 88
horizontal_frame: str = "-" * 90
vertical_frame: str = "|"
phrase: str = "phrase"
translate: str = "translate"
correct: str = "correct"
width_id: int = 5
width_en: int = 35
width_ru: int = 30

def max_id(cards: list[dict]) -> int:
    """build id for a new card"""
    return max((card["id"] for card in cards), default=0) + 1


def add_card(cards: list[dict]) -> None:
    """adding new card for list"""
    while True:
        front: str = input("Enter a phrase for English \n").strip()
        back: str = input("How do you spell that for ru \n").strip()
        if front and back:
            break
        else:
            print("\nInput must not be empty !!!")
    id_card: int = max_id(cards)
    new_card: dict = {
        "id": id_card,
        "front": front,
        "back": back,
        "added_at": "2026-01-01",
        "source": "",
        "stats": {
            "attempts": 0, 
            "correct": 0, 
            "last_seen": None}
    }
    cards.append(new_card)
    return


def list_cards(cards: list[dict]) -> None:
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
            en: list = card["front"]
            ru: list = card["back"]
            stat: dict = f"{card["stats"]["correct"]}/{card["stats"]["attempts"]}"
                
            all_info: str = f"""
                    |{i:^{width_id}}| {en:<{width_en}} | {ru:<{width_ru}} |    {stat}    |"""
            print(all_info)


def show_banner() -> None:
    """Shows banner on startup"""
    banner: str = f"""
                    {corner}{upright*h_width}{upleft*h_width}{corner}
                    {site}{sign:^{all_width}}{site}
                    {corner}{upright*h_width}{upleft*h_width}{corner}"""
    print(banner)


def show_menu() -> None:
    """Show menu bar"""
    cli: str = f"""
                    {site}{' ' * all_width}{site}
                    {site}{paragraph_1:^{all_width}}{site}
                    {site}{paragraph_2:^{all_width}}{site}
                    {site}{paragraph_3:^{all_width}}{site}
                    {site}{paragraph_4:^{all_width}}{site}
                    {site}{paragraph_5:^{all_width}}{site}
                    {site}{paragraph_6:^{all_width}}{site}
                    {site}{paragraph_7:^{all_width}}{site}
                    {site}{site:>{all_width+1}}
                    {corner}{upright*h_width}{upleft*h_width}{corner}"""
    print(cli)


def input_check(user_input: str,) -> bool:
    """Accepts user input and performs validation"""
    flag: bool = False
    # Check for ""
    if not user_input:
        print("Select one of the menu items:", paragraph_list)
        flag = True
    # Check for !*@%^#$*#^)$)*(^%#$)
    elif user_input:
        if re.fullmatch(r'[^\w\s]+', user_input):
            print("Select one of the menu items:", paragraph_list)
            flag = True
    # If the input contains only numeric values, check the menu range.
    if user_input.isdigit():
        first_char: int = int(user_input[0])
        if (first_char < 1 or first_char > 7):
            print("Select one of the menu items:", paragraph_list)
            flag = True
    return flag


def get_choice(prompt: str, valid: tuple[str, ...]) -> str:
    """Check users menu input"""
    while True:
        user_input: str = input(prompt).strip().lower().replace(".", "").replace(" ", "")
        # check for empty input
        if input_check(user_input):
            continue
        for item in valid:
            # 3train == user_input
            lower_no_space_item: str = item.lower().replace(".","").replace(" ", "").strip()
            # 3 or train == user_input
            parts_item: list[str] = item.lower().split()
            # 3t == user_input
            if (lower_no_space_item.startswith(user_input)  or 
                    user_input in parts_item or 
                    user_input == lower_no_space_item) :
                    return item