import studybuddy.storage
import studybuddy.cli
import studybuddy.math_utils
import mypackage.greetings

selected: str = "You did selected "
stub: str = "\n This feature will be implemented later"
user_exit: str = "\n GoodBye!"
DATA_FILE: str = "data.json"

running: bool = True

def run_app() -> None:
     mypackage.greetings.say_hello("Roma")
     """Main running App"""
     data: dict = studybuddy.storage.load_data(DATA_FILE)
     # Print banner
     studybuddy.cli.show_banner()
     while True:
          # Print menu
          studybuddy.cli.show_menu()
          choice: str = studybuddy.cli.get_choice("Select menu item: \n", studybuddy.cli.paragraph_list)
          menu_string: list[str] = choice.replace(".","").split()
          match menu_string[0]:
               case "1":
                    studybuddy.cli.add_card(data["cards"])
                    studybuddy.storage.save_data(data, DATA_FILE)
                    print(f"Card was added. {len(data["cards"])} cards in total")
               case "2":
                    studybuddy.cli.list_cards(data["cards"])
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
                    break

if __name__ == "__main__":
     run_app()