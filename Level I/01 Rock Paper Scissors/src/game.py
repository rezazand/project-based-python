import random 
class RockPaperScissors():
    states = {
        ('rock','scissors'): "Rock crushes Scissors",
        ('scissors','paper'): "Scissors cut Paper",
        ('paper','rock'): "Paper covers Rock"
    }

    def __init__(self):
        self._score = {'computer':0, 'user':0}

    def play(self, user):
        computer = random.choice(['rock','paper','scissors'])
        if (user,computer) in self.states:
            self._score['user'] +=1
            return f"You win, {self.states[(user,computer)]}."
        elif (computer,user) in self.states:
            self._score['computer'] +=1
            return f"You Lost, {self.states[(computer,user)]}."
        
        return f"We have a tie, both came with {user}."
    
    @property
    def score(self):
        return self._score


if __name__ == "__main__" :
    choices = ['rock','paper','scissors']
    game = RockPaperScissors()
    while True:
        user_choise = input("Enter your choise (1.Rock/2.Paper/3.Scissors/4.Exit):")
        
        if not user_choise.isnumeric() or int(user_choise) not in range(1,5) :
            print("The Value provided is not valied.")
            continue

        if int(user_choise) == 4:
            break
        
        res = game.play(choices[int(user_choise) -1])
        print(f"{res}\nyou: {game.score['user']} -- computer: {game.score['computer']}")

