from typing import Any
from storage import load_questions_from_json as load_questions
from rich.console import Console
console = Console()

question:Any = load_questions()
BONUS = 10
PENALTY = 3
points = 0
while True:
    choice: str = input("start game:1 \n quit:2 \n your choice ?")
    if choice == "1":
        for questions in question:

            question:Any = questions["question"]
            option:Any = questions["options"]
            answer:Any = questions["answer"] 

            console.print(question, style="bold green")
            for option in option:
                console.print(option)
            user_answer = input("your answer:").upper()
            possible_answer: list[str] = ["A", "B", "C", "D"]
            if user_answer not in possible_answer:
                console.print("you can choose A to D")
                exit()
            if user_answer == answer:
               points += BONUS
               console.print("yes!that is correct")
            else:
                points -= PENALTY
                console.print("no!")

            print("Your score: ", points)
    else:
       print("Bye")
       exit()

          

