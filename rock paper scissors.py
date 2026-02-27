#coding results for game of rock paper scissors
print("ROCK PAPER SCISSORS! REI VS REMI! WHO WILL WIN?!")
ins = input("Do you need instructions? Type yes if you do: ")
if ins.lower() == "yes":
    print("You choose what Rei and Remi each play.")
    print("0 = rock")
    print("1 = scissors")
    print("2 = paper")
    print("Then, you click enter and I'll give you the result of the game.")

while True:
    rei = input("Rei:")
    remi = input("Remi: ")
    try:
        a = int(rei)
        b = int(remi)
        c = a - b
        if 0 <= a <= 2 and 0 <= b <= 2:
            if c == 0:
                print("TIE!")
            if c == 1 or c == -2:
                print("REMI WINS!")
            if c == -1 or c == 2:
                print("REI WINS!")
        else:
            print("Enter your numbers as instructed, moron OwO")
        qui = input("Do you want to continue? Answer no if you want to quit: ")
        if qui.lower() == "no":
            print("Goodbye!")
            break
    except ValueError:
        print("Enter your numbers as instructed, imbecile -_-")
        que = input("Do you want to continue? Answer no if you want to quit: ")
        if que.lower() == "no":
            print("Goodbye!")
            break
