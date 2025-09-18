def collatz(n):
    '''
    Purpose:
    carries out the collatz and returns the total number of sequences it took to reach 1.

    Parameter:
    n: the initial number. (int)

    Return value:
    the total number of terms in the collatz sequence. (int)
    '''
    if n == 1:
        return 1
    elif n % 2 == 0:
        new_n = n // 2
        return 1 + collatz(new_n)
    else:
        new_n = (3 * n) + 1
        return 1 + collatz(new_n)
    

if __name__ == '__main__':
    print(collatz(5)) # should output 6
    print(collatz(1)) # Should output 1
    print(collatz(123)) # Should output 47


def all_names(first_names, last_names, length):
    '''
    Purpose: 
    get combinations of first and last names that are of a specified length.

    Parameter:
    first_names: a list of first names. (list)
    last_names: a list of last names. (list)
    length: the length of the full names including the space character between the first and last name. (int)

    Return value:
    a list containing of first and last names that are of the length that's passed down as an argument. (list)


    '''
    if length == 0 or first_names == [] or last_names == []:
        return []
    elif len(first_names[0] + ' ' + last_names[-1]) == length:
        return ([first_names[0] + ' ' + last_names[-1]] + all_names(first_names[1:], last_names[:-1], length))
    elif len(first_names[0] + ' ' + last_names[-1]) > length:
        return all_names(first_names[:], last_names[:-1], length)
    else:
        return all_names(first_names[1:], last_names, length)

if __name__ == '__main__':
    #Should output ['Alex Le']
    print(all_names(['Alex', 'Rachel'], ['Le', 'Reich'], 7))

    #Should output ['Emmet Carlson', 'Emilie Nemitz']
    print(all_names(['Jack', 'Emmet', 'Emilie', 'Gayathri'],
                    ['Nemitz', 'Carlson', 'Hoversten'], 13))

    #Should output []
    print(all_names(['Nikki', 'Matthew'],
                    ['Ortiz', 'Gollamudi', 'Schoenzeit'], 14))

    #Should output ['Henry Bazell', 'Jedell Udupa', 'Rachita Omar']
    print(all_names(['Henry', 'Jedell', 'Rachita', 'Ibraheem'],
                    ['Omar', 'Udupa', 'Bazell', 'Gajjela'], 12
                    ))

def baking_contest(time_left, pastries):
    '''
    Purpose: Calculates the maximum possible score in a timed baking contest.

    Parameter:
    time_left: The amount of time that is left in the contest, in minutes. (Int)
    pastries: A nested list where each inner list contains the name of the cake as the first element (str),
              the time required to build the cake as the second element (int), and the score awarded for
              making the cake as a third element (int). (list)

    Return Value: Returns the maximum possible score that you could get in the remaining time. (int)
    '''



    if time_left <= 0 or pastries == []:
        return 0
    if time_left >= pastries[0][1]:
        points_with_first_pastry = pastries[0][2] + baking_contest(time_left -pastries[0][1], pastries[1:])
    else:
        points_with_first_pastry = 0

    points_without_first_pastry = baking_contest(time_left, pastries[1:])

    return max(points_with_first_pastry, points_without_first_pastry)


if __name__ == '__main__':
    #Should output 50 (real way) or 100 (easy way)
    #Gujiya + Taiyaki
    print(baking_contest(92, [['Gujiya', 55, 30],
                    ['Taiyaki', 35, 20],
                    ['Conejito', 60, 40],
                    ['Apple Strudel', 40, 10]]))
    #Should output 40 (real way) or 100 (easy way)
    #Conejito
    print(baking_contest(76, [['Gujiya', 55, 30],
                    ['Taiyaki', 35, 20],
                    ['Conejito', 60, 40],
                    ['Apple Strudel', 40, 10]]))  

    #Should output 88 (real way) or 142 (easy way)
    #Beaver Tail + Makmur + Pionono + Sfenj
    print(baking_contest(147, [['Alfajores', 30, 14],
                               ['Banket', 25, 16],
                               ['Beaver Tail', 50, 30],
                               ['Fa Gao', 55, 24],
                               ['Makmur', 45, 25],
                               ['Pionono', 22, 15],
                               ['Sfenj', 30, 18]]))

    #Should output 142 (real way) or 142 (easy way)
    #Enough time to get every pastry
    print(baking_contest(300, [['Alfajores', 30, 14],
                               ['Banket', 25, 16],
                               ['Beaver Tail', 50, 30],
                               ['Fa Gao', 55, 24],
                               ['Makmur', 45, 25],
                               ['Pionono', 22, 15],
                               ['Sfenj', 30, 18]]))

    #Should output 0 (real way) or 142 (easy way)
    #Not enough time for any pastries
    print(baking_contest(21, [['Alfajores', 30, 14],
                               ['Banket', 25, 16],
                               ['Beaver Tail', 50, 30],
                               ['Fa Gao', 55, 24],
                               ['Makmur', 45, 25],
                               ['Pionono', 22, 15],
                               ['Sfenj', 30, 18]]))


    
class Basket:
    def __init__(self, name, apples, pears):
        self.name = name
        self.apples = apples
        self.pears = pears

    def get_name(self):
        return self.name
    
    def set_name(self, new_name):
        self.name = new_name

    def __add__(self, other):
        new_name = self.get_name() + ' & ' + other.get_name()    
        apples_sum = self.apples + other.apples
        return Basket(new_name, apples_sum, 0)
    
first = Basket('Yzma', 5, 7)
print(first.get_name())
first.set_name('Kronk')
print(first.name)
'Kronk'
second = Basket('Pacha', 12, 4)
combined = first + second
print(combined.name)
'Kronk & Pacha'
print(combined.apples)
17
print(combined.pears)
0
third = Basket('Kuzco', 8, 10)
combined2 = first + third
print(combined2.name)
'Kronk & Kuzco'
print(combined2.apples)
13
print(combined2.pears)
0