import random
choice = ["rock", "paper", "scissors"]
rules = {
   "rock": "scissors",
   "paper": "rock",
   "scissor": "paper"
}

user_score = 0
computer_score = 0
ties = 0

for I in range(5):
 print(f"\n---Round{i+1}---")
computer_choice = rondom.choice(choices)

while True:
 User_choice = input("enter your choice (rock,  paper, scissor) :").lower()
if user_choice in choice:
  break
else:
 print("invalid choice. Please choose rock, paper, or scissor.")

if user_choice==computer_choice:
 print("it's a tie!")
ties +=1
elifrules[user_choice] == computer_choice
 print("You win!")
user_score += 1
 print("You lose!")

computer_score += 1
 print("\n---Game Over---")
 print(f"User win: {user_score}")
 print(f"computer wins:7 {computer_score}")
 print(f"Ties: {ties}")

if user_score > computer_score:
 print("Overall Winner: User")

elifcomputer_score > user_score
 print("Overall Winner: computer")
else:
 print("Overall Winner:Tie")
