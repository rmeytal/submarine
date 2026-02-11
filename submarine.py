import random

def play_submarine() -> None:
    print("Randomly placing a submarine in a 10x10 grid.")
    submarine_location = (random.randrange(1, 10), random.randrange(1, 10))
    
    guess = (int(input("Enter x coordinate: ")), int(input("Enter y coordinate: ")))
    tries = 1

    while guess != submarine_location:
        if ((guess[0] in range(submarine_location[0] - 1, submarine_location[0] + 2)) and
            (guess[1] in range(submarine_location[1] - 1, submarine_location[1] + 2))):
            print("Close!")
        elif (guess[0] == submarine_location[0]) or (guess[1] == submarine_location[1]):
            print("Interesting...")
        else:
            print("Keep thinking...")

        guess = (int(input("Enter x coordinate: ")), int(input("Enter y coordinate: ")))
        tries += 1

    print(f"Exactly! Got it in {tries} tries.")

if __name__ == "__main__":
    play_submarine()