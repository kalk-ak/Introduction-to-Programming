import random

def total_cost(orders, prices):
    '''
    Purpouse:
    calculates the total_cost based on the prices of the items and the amount that is ordered.

    Parameter:
    orders: the food items the customer wants and their ammounts. (dict)
    Prices: the price of each food. (dict)

    Return Value:
    the total price of the customers order. (float)

    '''
    total = 0
    for order in orders:
        for i in range(orders[order]):
            total += prices[order]
    return total

def follows(text):
    '''
    Purpose:
    returns a word and a list of words that follow that word

    Parameter:
    text: a sentence or a sequence of words. (str)

    return value: a dictionary that has the word as a key and the list of words as the value. (dict)
    '''
    word_dict = {}
    word_lst = text.split()
    for i in range(len(word_lst) - 1):
        if word_lst[i] not in word_dict:
            word_dict[word_lst[i]] = [word_lst[i + 1]]
        else:
            word_dict[word_lst[i]].append(word_lst[i + 1])

    return word_dict

if __name__ == '__main__':
    print(follows('what is that there'))
    print(follows('one fish two fish red fish blue fish blue'))
    


def suggest(current, follows_dict):
    '''
    Purpose:
    Returns a list of suggestions (words) based on the dictionary passed as an argument.

    Parameters: 
    current: The current word that we are looking for a suggestion for. (str)
    follows_dict: A dictionary that has words as keys and lists of following words as values.(dict)

    Return value: List of words that can follow the current word. (list)
    '''
    if current in follows_dict:
        return follows_dict[current]
    else:
        lst_of_word = []
        for values in follows_dict.values():
            lst_of_word.extend(values)
        return lst_of_word

    

if __name__ == '__main__':
    print()
    print(suggest('two', {'One':['two'], 'two':['three'], 'three':['four']}))
    print(suggest('garbage', {'One':['two'], 'two':['three'], 'three':['four']}))
    print(suggest('fish', {'one': ['fish'], 'fish': ['two', 'red', 'blue', 'blue'], 'two': ['fish'], 'red': ['fish'], 'blue': ['fish']}))
    print(suggest('you.', {'Never': ['gonna', 'gonna', 'gonna'], 'gonna': ['give', 'let', 'run'], 'give': ['you'], 'you': ['up.', 'down.'], 'up.': ['Never'], 'let': ['you'], 'down.': ['Never'], 'run': ['around'], 'around': ['and'], 'and': ['desert'], 'desert': ['you.']}))


def random_sent(fname, max_length):
    '''
    Purpose: 
    Generates a random sentence.

    parameter: 
    fname: the file name we get the words form(str)
    max_length: lenght of the sentence that's generated(int)

    return value: the sentence generated (str)
    '''
    if max_length <= 0:
        return ''
    
    with open(fname, 'r') as file:
        contents = file.read()
    
    word_dict = follows(contents)
    words = contents.split()
    current_word = random.choice(words)
    sentence = [current_word]
    
    for i in range(max_length - 1):
        if '.' in sentence[-1] or '!' in sentence[-1] or '?' in sentence[-1]:
            return ' '.join(sentence)
        
        next_words = word_dict.get(current_word, [])
        
        if not next_words:
            return ' '.join(sentence)

        current_word = random.choice(next_words)
        sentence.append(current_word)

    return ' '.join(sentence)

if __name__ == "__main__":
    print(random_sent('wizard.txt', 10))  # Replace 'wizard.txt' with your actual file name



if __name__ == "__main__":
    print(random_sent('wizard.txt', 10))


