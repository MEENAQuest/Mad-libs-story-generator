print("=== Welcome to the Mad Libs Generator! ===")

for i in range(100):  # Loop will run up to 100 times unless user stops
    # Collecting words from the user
    noun = input("Enter a noun: ")
    verb = input("Enter a verb: ")
    adjective = input("Enter an adjective: ")
    place = input("Enter a place: ")

    # Conditional check
    if noun == "" or verb == "" or adjective == "" or place == "":
        print("Please fill in all the blanks!")
    else:
        # Story template with user inputs
        print("\n--- Here's your story ---")
        print(f"Once upon a time in {place}, there was a {adjective} {noun} who loved to {verb} all day long!")
        print("--------------------------")

    # Ask to play again
    play_again = input("Do you want to make another Mad Lib? (yes/no): ")
    if play_again.lower() != "yes":
        break

print("Thanks for playing Mad Libs!")
