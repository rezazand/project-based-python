from src.utils.input_validator import get_valid_input
from src.game_logic.number_generator import generate_random_number
from src.game_logic.scorer import Scorer
from src.game_logic.hint_generator import provide_hint


def main():
    number = generate_random_number()
    scorer = Scorer(100)

    while(True):
        user_input = get_valid_input(1,100)
        
        if number == user_input:
            wanna_play = input(f'Correct! You guessed the number! Your score is {scorer.score}, Do you wanna play again? (y/n) :')
            if wanna_play =='y':
                number =generate_random_number()
                scorer.score = 100
                continue
            else:
                print("Goodbye.")
                break
        else:
            print(provide_hint(user_input, number))
            scorer.reduce_score()


if __name__ == '__main__':
    main()
