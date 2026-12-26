from rich.console import Console
console = Console()

question: list[str] = [
    ("who is the beast football playear in the word",
     ["mesi", "cr7", "daei", "karami"], "A"),
    ("who is the beast actor in the wourd",
     ["golzar", "pit", "jim", "tom"], "B"),
    ("what is the beast car in the wourd", [
     "bmw", "benz", "pride", "pars"], "C"),
]
BONUS = 10
PENALTY = 3
points = 0
while True:
    choice: str = input("start game:1 \n quit:2 \n your choice ?")
    if choice == "1":
        for question, option, correct in question:
            console.print(question, style="bold green")
            for option in option:
                console.print(option)
            user_answer = input("your answer:").upper()
            possible_answer: list[str] = ["A", "B", "C", "D"]
            if user_answer not in possible_answer:
                console.print("you can choose A to D")
                exit()
            if user_answer == correct:
               points += BONUS
               console.print("yes!that is correct")
            else:
                points -= PENALTY
                console.print("no!")

            print("Your score: ", points)
    else:
       print("Bye")
       exit()

          

