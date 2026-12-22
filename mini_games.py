import random
import getpass

# GAME STATISTICS
scores = {
    "Rock Paper Scissors": 0,
    "Hangman": 0,
    "Number Guessing": 0
}

played = 0
wins = 0

# MAIN MENU
while True:

    print("\n========== MINI GAMES COLLECTION ==========")
    print("1. Rock Paper Scissors")
    print("2. Hangman")
    print("3. Number Guessing Game")
    print("4. View Statistics")
    print("5. Exit")

    try:
        ch = int(input("\nEnter your choice: "))
    except ValueError:
        print("Enter a valid menu number!")
        continue

    # ==========================================
    # GAME 1: ROCK PAPER SCISSORS
    # ==========================================

    if ch == 1:

        print("\n===== ROCK PAPER SCISSORS =====")
        print("1. Easy")
        print("2. Hard")

        level = input("Choose difficulty: ")

        if level not in ["1", "2"]:
            print("Invalid difficulty!")
            continue

        choices = ["rock", "paper", "scissors"]
        rules = {
            "rock": "scissors",
            "paper": "rock",
            "scissors": "paper"
        }

        us = 0
        cs = 0
        history = []

        print("\nFirst to 3 points wins!")
        played += 1

        while us < 3 and cs < 3:

            u = input("\nEnter rock, paper or scissors: ").lower()

            if u not in choices:
                print("Invalid choice!")
                continue

            if level == "1" or len(history) == 0:
                c = random.choice(choices)

            else:
                # Computer studies previous choices
                common = max(set(history), key=history.count)
                c = rules[common]

            print("Computer chose:", c)

            history.append(u)

            if u == c:
                print("Draw!")
            elif rules[u] == c:
                print("You win this round!")
                us += 1
            else:
                print("Computer wins this round!")
                cs += 1

            print("Your score:", us)
            print("Computer score:", cs)

        if us == 3:
            print("\nCongratulations! You won the match!")
            scores["Rock Paper Scissors"] += 50
            wins += 1
        else:
            print("\nComputer won the match!")

    # ==========================================
    # GAME 2: HANGMAN
    # ==========================================

    elif ch == 2:

        print("\n========== HANGMAN ==========")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")

        level = input("Choose difficulty: ")

        if level == "1":
            words = ["elephant", "mountain", "computer",
                     "football", "hospital"]
            tries = 8

        elif level == "2":
            words = ["programming", "architecture",
                     "electricity", "photography",
                     "technology"]
            tries = 7

        elif level == "3":
            words = ["communication", "extraordinary",
                     "responsibility", "investigation",
                     "transformation"]
            tries = 6

        else:
            print("Invalid difficulty!")
            continue

        word = random.choice(words)
        guessed = []
        hints = 2

        print("\nThe word has", len(word), "letters.")
        print("You have", tries, "lives.")
        print("You can request 2 hints.")
        played += 1

        while tries > 0:

            display = ""

            for letter in word:
                if letter in guessed:
                    display += letter + " "
                else:
                    display += "_ "

            print("\nWord:", display)
            print("Lives:", tries)
            print("Guessed letters:", guessed)

            if all(x in guessed for x in word):
                print("\nYou guessed the word!")
                break

            guess = input(
                "\nEnter a letter or type hint: "
            ).lower().strip()

            if guess == "hint":

                if hints > 0:
                    hidden = [x for x in word if x not in guessed]

                    if hidden:
                        h = random.choice(hidden)
                        guessed.append(h)
                        hints -= 1
                        print("Hint revealed:", h)
                    else:
                        print("No hidden letters left!")

                else:
                    print("No hints remaining!")

                continue

            if len(guess) != 1 or not guess.isalpha():
                print("Enter a single alphabet!")
                continue

            if guess in guessed:
                print("Already guessed!")
                continue

            guessed.append(guess)

            if guess in word:
                print("Correct guess!")
            else:
                print("Wrong guess!")
                tries -= 1

        if all(x in guessed for x in word):
            points = tries * 10 + 20
            print("You won!")
            print("The word was:", word)
            print("Points earned:", points)

            scores["Hangman"] += points
            wins += 1

        else:
            print("\nGame over!")
            print("The correct word was:", word)

    # ==========================================
    # GAME 3: NUMBER GUESSING
    # ==========================================

    elif ch == 3:

        print("\n===== NUMBER GUESSING GAME =====")
        print("1. Easy (1-50)")
        print("2. Medium (1-100)")
        print("3. Hard (1-500)")

        level = input("Choose difficulty: ")

        if level == "1":
            limit = 50
            attempts = 8

        elif level == "2":
            limit = 100
            attempts = 7

        elif level == "3":
            limit = 500
            attempts = 8

        else:
            print("Invalid difficulty!")
            continue

        n = random.randint(1, limit)
        print("\nGuess a number between 1 and", limit)
        print("You have", attempts, "attempts.")

        played += 1
        success = False

        while attempts > 0:

            try:
                x = int(input("\nEnter your guess: "))
            except ValueError:
                print("Enter a valid number!")
                continue

            if x < 1 or x > limit:
                print("Number is outside the range!")
                continue

            attempts -= 1

            if x == n:
                print("\nCorrect! You found the number!")
                success = True
                break

            elif x < n:
                print("Too low!")

            else:
                print("Too high!")

            if abs(x - n) <= 5:
                print("You are very close!")

            elif abs(x - n) <= 15:
                print("You are getting closer!")

            print("Attempts remaining:", attempts)

        if success:
            points = (attempts + 1) * 10
            scores["Number Guessing"] += points
            wins += 1

            print("Points earned:", points)

        else:
            print("You lost!")
            print("The secret number was:", n)

    # ==========================================
    # GAME STATISTICS
    # ==========================================

    elif ch == 4:

        print("\n========== PLAYER STATISTICS ==========")

        print("Games played:", played)
        print("Games won:", wins)

        if played > 0:
            rate = (wins / played) * 100
            print("Win percentage:", round(rate, 2), "%")

        print("\n========== SCOREBOARD ==========")

        for game, score in scores.items():
            print(game, ":", score)

        best = max(scores, key=scores.get)

        if max(scores.values()) > 0:
            print("\nHighest scoring game:", best)
            print("Highest score:", scores[best])
        else:
            print("\nPlay a game to start your scoreboard!")

    # ==========================================
    # EXIT
    # ==========================================

    elif ch == 5:

        print("\n========== FINAL REPORT ==========")
        print("Games played:", played)
        print("Games won:", wins)

        print("\nFinal Scores:")

        for game, score in scores.items():
            print(game, ":", score)

        print("\nThank you for playing!")
        break

    else:
        print("Invalid menu choice!")
