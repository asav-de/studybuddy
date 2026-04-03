import studybuddy.storage
import studybuddy.cli
import studybuddy.models

selected: str = "You did selected "
stub: str = "\n This feature will be implemented later"
user_exit: str = "\n GoodBye!"
DATA_FILE: str = "data.json"

def greeting(name: str) -> None:
    print(f"Hello {name}! Let us learn together!\n")

def run_app() -> None:
    """Main running app"""
    running: bool = True
    # Print banner
    studybuddy.cli.show_banner()
    users_name: str = input("Enter your name please\n").strip()
    greeting(users_name)
    data: list[studybuddy.models.Card]= studybuddy.storage.load_data(DATA_FILE)
    while running:
        # Print menu
        studybuddy.cli.show_menu()
        choice: str = studybuddy.cli.get_choice(
            "Select menu item: \n", studybuddy.cli.MENU_ITEMS)
        menu_string: list[str] = choice.replace(".", "").split()
        match menu_string[0]:
            case "1":
                studybuddy.cli.add_card(data)
                studybuddy.storage.save_data(data, DATA_FILE)
            case "2":
                studybuddy.cli.list_cards(data)
            case "3":
                print(f"{selected} {choice}. {stub}")
            case "4":
                print(f"{selected} {choice}. {stub}")
            case "5":
                print(f"{selected} {choice}. {stub}")
            case "6":
                print(f"{selected} {choice}. {stub}")
            case "7":
                print(f"{selected} {choice}. {user_exit}")
                running = False


if __name__ == "__main__":
    run_app()
