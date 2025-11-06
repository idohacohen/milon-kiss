from typing import Dict, List, Callable

MILON: Dict[str, str] = {}

COMMANDS_STRING = "commands:\n"\
                  "1. search fo a word\n"\
                  "2. add a word\n"\
                  "3. delete a word\n"\
                  "4. exit"


def get_prompt() -> int:
    """get command number from user"""
    print(COMMANDS_STRING)
    return int(input("Enter command number: "))


def search_word() -> None:
    """search for a word in the dictionary"""
    word = input("enter word to search: ")
    if word in MILON:
        print(MILON[word])
    else:
        print("word not found")


def add_word() -> None:
    """add a word to the dictionary"""
    word = input("enter word to add: ")
    meaning = input("enter meaning of the word: ")
    MILON[word] = meaning


def delete_word() -> None:
    """delete a word from the dictionary"""
    word = input("enter word to delete: ")
    if word in MILON:
        del MILON[word]
        print("word deleted")
    else:
        print("word not found")


def main() -> None:
    """main function to run the dictionary program"""
    command_functions: List[Callable[[], None]] = [
        search_word,
        add_word,
        delete_word
    ]
    loop = True
    while loop:
        command_number = get_prompt()
        if command_number == 4:
            print("exiting the program")
            loop = False
        elif 1 <= command_number <= 3:
            result = command_functions[command_number - 1]()
            if result is not None:
                print(result)
        else:
            print("invalid command number")


if __name__ == "__main__":
    main()
