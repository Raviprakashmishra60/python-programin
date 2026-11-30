
import random

def game():
    print("You are playing the game...")
    score = random.randint(1, 62)

    # Fetch the hiscore
    with open("chapter9/PS/hiscore.txt") as f:
        hiscore = f.read()

    if(hiscore == ""):
        hiscore = 0
    else:
        hiscore = int(hiscore)

    print(f"Your score: {score}")

    if(score > hiscore):
        # Write this hiscore to the file
        with open("hiscore.txt", "w") as f:
            f.write(str(score))

    return score

game()

