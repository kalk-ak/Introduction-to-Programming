
def cross(u, v):
    '''
    Purpose:
    It finds the cross product of the two vectors that are passed 
    as an argument as a list.

    Parameter:
    u: The first vector. (list)
    v: The second vector. (list)

    Return value:
    The cross product of the two list. (list)
    '''
    first_element = (u[1] * v[2]) - (u[2] * v[1]) 
    second_element = (u[2] * v[0]) - (u[0] * v[2])
    third_element = (u[0] * v[1]) - (u[1] * v[0])
    return [first_element, second_element, third_element]


def all_names(first_names, last_names, length):
    '''
    Purpose:
    Get the combinations of first and last names which are length (passed as an argument) 
    characters long including the space character betten the first and last name.

    Parameter:
    first_names: list of all the first names. (list)
    last_names: list of all the last names. (list)
    length: the length of the full names. (int)

    Return value:
    list of full names that are length(passed as an argument) characters long. (list)
    
    '''
    list_of_names = []

    for first in first_names:
        for last in last_names:
            name = f'{first} {last}' 
            if len(name) == length:
                list_of_names.append(name)
    return list_of_names
            

if __name__ == '__main__':

    #Should output ['Alex Le']
    print(all_names(['Rachel', 'Alex', 'Roshan'], ['Le', 'Reich'], 7))

    #Should output ['Emmet Carlson', 'Emilie Nemitz', 'Laura Carlson']
    print(all_names(['Emmet', 'Jack', 'Emilie', 'Gayathri', 'Laura'],
                    ['Hoversten', 'Nemitz', 'Carlson'], 13))
    #Should output ['Will Gajjela', 'Will Fannoun', 'Rachita Omar',
    #'Rachita Olig', 'Galaan Udupa', 'Jedell Udupa', 'Henry Bazell']
    print(all_names(['Will', 'Rachita', 'Galaan', 'Ibraheem',
                     'Jedell', 'Henry'],
                    ['Gajjela', 'Bazell', 'Udupa', 'Omar',
                     'Fannoun', 'Yalartai', 'Olig'], 12))


def change_key(notes, up):
    '''
    Purpose: takes a list of string notes each of which represents one of the 
    12 possible musical notes (A, A#, B, C, C#, D, D#, E, F, F#, G, G#)
    and scales each note up (passed as an argument) times.

    parameter:
    notes: the list of string notes to be scaled. (list)
    sclae: the amount each note is going to get shifted. (int)

    Return vale:
    list that is shifted according to the amount specified as the argument. (list)


    '''
    
    scale = ['A', 'A#', 'B', 'C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#']
    new_note = []

    for note in notes:
        new_index = (int(scale.index(note)) + up) % 12 # gets the new index of the notes
        new_note.append(scale[new_index])

    return new_note


















   





         



