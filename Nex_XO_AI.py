# ==================================================
print("="*50)
print("        WELCOME TO Nex-XO AI 🎮")
print("="*50)


print("      Intelligent Tic-Tac-Toe Game🤖")
print("            ~Developed by SS")
# ==================================================

player_name = input("\n👤 Enter your name: ")

print(f"\n👋 Welcome, {player_name}!")
print("🤖 I am Nex-XO AI.")
print("🎯 Let's see if you can beat me!\n")

player_score = 0
ai_score = 0
draw_score = 0


import random

# Game Board
board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]


# Display the Board
def display_board():

    print()

    for row in board:
        print(" | ".join(row))
        print("-" * 9)


# Player Move
def player_move():
    print(f"\n✊ {player_name}, it's your turn!")


    while True:

        row = int(input("Enter your row (0-2): "))
        column = int(input("Enter your column (0-2): "))

        # Check if position is inside the board
        if row < 0 or row > 2 or column < 0 or column > 2:
            print("\n⚠ Invalid Position! Try again.\n")
            continue

        # Check if cell is empty
        if board[row][column] == " ":
            board[row][column] = "X"
            break

        else:
            print("\n❌ Position already occupied!")
            print("Choose another position.\n")


# AI Move
def ai_move():

    print("\n🤖 Nex-XO AI is thinking...")

    while True:

        row = random.randint(0, 2)
        column = random.randint(0, 2)

        if board[row][column] == " ":
            board[row][column] = "O"
            break


# Check Winner
def check_winner(symbol):

    # Check Rows
    for row in board:
        if row[0] == row[1] == row[2] == symbol:
            return True

    # Check Columns
    for column in range(3):
        if board[0][column] == board[1][column] == board[2][column] == symbol:
            return True

    # Check Main Diagonal
    if board[0][0] == board[1][1] == board[2][2] == symbol:
        return True

    # Check Opposite Diagonal
    if board[0][2] == board[1][1] == board[2][0] == symbol:
        return True

    return False


# Check Draw
def check_draw():

    for row in board:
        if " " in row:
            return False

    return True

# Reset the board
def reset_board():

    global board

    board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

# Display Scoreboard
def show_scoreboard():

    print("\n" + "=" * 40)
    print("🏆 SCOREBOARD")
    print("=" * 40)

    print(f"👤 {player_name}: {player_score}")
    print(f"🤖 Nex-XO AI: {ai_score}")
    print(f"🤝 Draws: {draw_score}")

    print("=" * 40)

# Game Instructions
def show_instructions():

    print("\n" + "=" * 50)
    print("             📖 GAME INSTRUCTIONS")
    print("=" * 50)

    print("🎯 Goal:")
    print("Get three of your symbols (X) in a row.")
    print()

    print("📝 Symbols:")
    print("You        : X")
    print("Nex-XO AI  : O")
    print()

    print("📍 Board Position Example")

    print("    0   1   2")
    print("0   • | • | •")
    print("   -----------")
    print("1   • | • | •")
    print("   -----------")
    print("2   • | • | •")

    print()
    print("👉 Enter the row number first.")
    print("👉 Then enter the column number.")
    print("👉 Numbers must be between 0 and 2.")

    print("\n🍀 Best of Luck!")
    print("=" * 50)




# Main Menu
def show_menu():

    print("\n" + "=" * 50)
    print("              🤖 NEX-XO AI MENU 🤖")
    print("=" * 50)

    print("1️. Start Game")
    print("2️. Game Instructions")
    print("3️. About Nex-XO AI")
    print("4️. Exit")

    print("=" * 50)

# About Project
def about():

    print("\n" + "=" * 50)
    print("              🤖 ABOUT NEX-XO AI")
    print("=" * 50)

    print("🎮 Project Name : Nex-XO AI")
    print("👩‍💻 Developed By : SS")
    print("💻 Language : Python")
    print("🤖 Opponent : Random AI")
    print("📌 Internship Project")

    print("=" * 50)



while True:

    show_menu()

    choice = input("\n👉 Enter your choice (1-4): ")

    if choice == "1":
        break

    elif choice == "2":
        show_instructions()

    elif choice == "3":
        about()

    elif choice == "4":
        print("\n👋 Thank you for playing Nex-XO AI!")
        exit()

    else:
        print("\n❌ Invalid Choice!")

# Main Game Loop

playing = True

while playing:

        reset_board()

        while True:

            display_board()

            player_move()

            if check_winner("X"):
                player_score += 1
                display_board()
                print(f"\n🏆 Congratulations, {player_name}! You Beat Nex-XO AI!")
                show_scoreboard()
                break

            if check_draw():
                draw_score += 1
                display_board()
                print("\n🤝 It's a Draw!")
                show_scoreboard()
                break

            ai_move()

            if check_winner("O"):
                ai_score += 1
                display_board()
                print("\n🤖 Nex-XO AI Wins!")
                show_scoreboard()
                break

            if check_draw():
                draw_score += 1
                display_board()
                print("\n🤝 It's a Draw!")
                show_scoreboard()
                break

        play_again = input("\n🔄 Do you want to play again? (yes/no): ").lower()

        if play_again != "yes":
            playing = False
            print(f"\n👋 Thanks for playing, {player_name}! See you next time.")