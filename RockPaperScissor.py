import random
score={"win":0,"Lose":0,"Tie":0}
arr=["paper","stone","scissor"]
def Menu():
    print(f"0. Paper \n1. Stone \n2. Scissor")
    Chances=3
    while Chances:
        computerMove=random.randint(0,2)
        option=int(input("Enter the option : "))
        if option==0 or option<len(arr):
            if arr[computerMove]==arr[option]:
                score["Tie"]+=1
            elif(arr[computerMove]=="paper" and arr[option]=="stone") or (arr[computerMove]=="stone" and arr[option]=="scissor") or (arr[computerMove]=="scissor" and arr[option]=="paper"):
                score["Lose"]+=1
            else:
                score["win"]+=1
            print(f"Your Choice : {arr[option]} ")
            print(f"Computer choice : {arr[computerMove]}")
        Chances-=1
    return score
Menu()
max=max(score.values())
if score['win']==max and score["win"]>score["Lose"] and  score["win"] >score["Tie"]:
    print(f"Your have high win {max/3*100}% ")
elif score['Lose']==max and score["win"]<score["Lose"] and  score["Lose"] >score["Tie"]:
    print(f"Your have high lose {max/3*100}% ")
elif score['Tie']==max:
    print(f"You tied with computer  {max/3*100}% ")