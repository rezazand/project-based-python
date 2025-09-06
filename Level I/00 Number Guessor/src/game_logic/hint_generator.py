def provide_hint(guess,actual_number):
    if guess > actual_number:
        return 'Too high!'
    elif guess < actual_number:
        return 'Too low!'