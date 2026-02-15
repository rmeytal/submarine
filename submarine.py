import random
from typing import Tuple

def is_close(guess: Tuple[int, int], location: Tuple[int, int]) -> bool:
    '''
    Returns True if 'guess' is in close range of 'location', otherwise false
    '''
    x_axis = guess[0] in range(location[0] - 1, location[0] + 2)
    y_axis = guess[1] in range(location[1] - 1, location[1] + 2)

    return x_axis and y_axis
    
def is_same_line(guess: Tuple[int, int], location: Tuple[int, int]) -> bool:
    '''
    Returns True if guess is in the same row/column as the location,
    otherwise false.
    '''
    x_axis = guess[0] == location[0]
    y_axis = guess[1] == location[1]

    return x_axis or y_axis

def get_guess() -> Tuple[int, int]:
    '''
    Reads a guess for the submarine's location from the user,
    returns as an integer tuple
    '''
    x_guess = input("Enter x coordinate: ")
    y_guess = input("Enter y coordinate: ")

    if not x_guess.isdigit() or not y_guess.isdigit():
        print("Coordinates must be integers, try again!")
        return get_guess()
    
    # Converting to integers for comparison and return
    x_guess = int(x_guess)
    y_guess = int(y_guess)

    # randint includes the upper range, range does not
    if not x_guess in range(1, 11) or not y_guess in range(1, 11):
        print("Coordinates must be between 1 and 10, try again!")
        return get_guess()
    
    return (x_guess, y_guess)

def play_submarine() -> None:
    # Randomly pick submarine's location
    print("Randomly placing a submarine in a 10x10 grid.")
    submarine_location = (random.randrange(1, 10), random.randrange(1, 10))
    
    guess = get_guess()
    tries = 1

    while guess != submarine_location:
        if is_close(guess, submarine_location):
            print("Close!")
        elif is_same_line(guess, submarine_location):
            print("Interesting...")
        else:
            print("Keep thinking...")

        guess = get_guess()
        tries += 1

    print(f"Exactly! Got it in {tries} tries.")

if __name__ == "__main__":
    play_submarine()