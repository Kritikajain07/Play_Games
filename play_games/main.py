from services.rps import play_rps
from services.dice import play_dice

def main():
    while True:
        print("\n===== Simple Game Menu =====")
        print("1. Play Stone–Paper–Scissors")
        print("2. Play Dice Roll Game")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            play_rps()   
        elif choice == "2":
            play_dice()  
        elif choice == "3":
            print("Thank you for playing! Have a great day.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
