def sound(weight):
    '''
    Purpose: 
    Returns a string value of the sound the dog makes based on its weight
    Parameter(s):
    weight: the weight of the dog rounded to the nearest pound(posetive int)
    return value:
    A string that represents the sound the dog makes (str)
    '''
    if weight < 13:
        return "Yip"
    elif 13 <= weight <= 30:
        return "Ruff"
    elif 31 <= weight <= 70:
        return "Bark"
    else:
        return "Boof"

if __name__ == '__main__':
    print(sound(6)) # Should output Yip
    print(sound(31)) # Should output Bark
    print(sound(13)) # Should output Ruff
    print(sound(71)) # Should output Boof


def sound2(weight, is_cat):
    '''
    Purpose: 
    returns a string that represents the sound dogs or cats make based on their weight.
    Parameter:
    weight: The weight of the dog or cat rounded to the nearest integer (int)
    is_cat: A boolean value of wether it's a cat or not (True/False)
    Return value:
    A string that represents the sound the dog or cat makes. (str)
    '''
    if is_cat is False:
        return sound(weight)
    elif is_cat is True:
        return "Meow"

if __name__ == '__main__':
    print(sound2(13, True)) # Should output Meow
    print(sound2(50, False)) # Should output Bark


def three_options(text, optionA, optionB, optionC):
    '''
    Purpose: 
    Promts the user with a question and prints three answer options A.,B., and C. It then returns the users answer.
    Parameter: 
    text: the question being asked (str)
    optionA: the first answer choice (str)
    optionB: the second answer choice (str)
    optionC: the third answer choice (str)
    Return value:
    the answer the player choice A, B, or C only (str)
    '''
    print(text)
    print('A.', optionA)
    print('B.', optionB)
    print('C.', optionC)
    answer = input('Choose A, B, or C: ')
    while not (answer == 'A' or answer == "B" or answer == 'C'):
        print("Invalid options, try again.")
        answer = input('Choose A, B, or C: ')
    return answer



def adventure():
    '''
    Purpose:
    promts the user with questions and returns a True or False depending on the users answer.
    Parameter:
    no parameter
    Return value: 
    Returns true if the user chooses the correct choice and false if the user  chooses an incorrect one (bool)
    '''
    answer = three_options('Choose: ', 'Sheep', 'Dogs', 'Cats')
    if answer == 'A':
        return True
    elif answer == 'B':
        answer = three_options('Choose: ', 'Milk', 'Soda', 'Juice')
        if answer == 'C' or answer =="B":
            print('Wrong')
            return False
        else:
            answer = three_options('Choose: ', 'Tiktok', 'Youtube', 'Whatsapp')
            if answer == 'A':
                print('Wrong')
                return False
            elif answer == 'C':
                return True
            else:
                answer = three_options('Choose: ', 'Monkey', 'Elephant', "Tiger")
                if answer == 'A' or answer == 'B':
                    return True
                else:
                    print('Wrong') 
                    return False
    else:
         answer = three_options('Choose: ', 'Monkey', 'Elephant', "Tiger")
         if answer == 'A' or answer == 'B':
             return True
         else: 
            print('Wrong')
            return False
         
if __name__ == '__main__':
    adventure()
                