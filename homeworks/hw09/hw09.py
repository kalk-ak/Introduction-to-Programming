def function_names(fname):
    """
    Purpose: 
    Returns a list of all the names in a text file that are functions.

    Parameter:
    fname: the name of the file.(str)

    Return value:
    a list of all the funtion names in a text file.(list)
    """

    lst_of_functions = []
    try:
        with open(fname, "r") as file:
            words = file.read()
        
        lst_of_words = words.split('def ')
        for word in lst_of_words:
            end_idx = word.find("(")
            function_name = word[:end_idx]
            lst_of_functions.append(function_name)
        
        return lst_of_functions[1:]

    except:
        print('Invalid filename')
        return lst_of_functions

if __name__ == "__main__":
    print(function_names('foo.py'))
    print(function_names('queue_things.py'))
    print(function_names('fake_file.py'))


def more_popular(fname, target):
    '''
    Purpose:
    returns a list of names that are more popular than the target name.

    Parameter:
    fname: the name of the csv.file. (str)
    target: the target name.

    Return value:
    a list of names that are more popular than the targt name.(list)
    '''

    with open(fname, "r") as file:
        contents = file.readlines()
    
  
    for line in contents:
        lst_line = line.split(',')
        if target == lst_line[0]:
            popularity = int(lst_line[1])
    
    name_lst = []
    for line in contents:
        lst_line = line.split(',')
        if int(lst_line[1]) > popularity:
            name_lst.append(lst_line[0])

    return name_lst

if __name__ == '__main__':
    print(more_popular('shortM.csv', 'Hoban'))
    print(more_popular('1880F.csv', 'Elizabeth'))
    print(more_popular('1920M.csv', 'John'))
    print(more_popular('2000F.csv', 'Rachel'))

def combine_names(infile1, infile2, outfile):
    '''
    Purpose: 
    writes a file that has the names and the combined popularity of two input files.

    Parameter:
    infile1: a csv file that contain names and their popularity.
    infile2: a csv file that contain names and their popularity.
    outfile: the name of the output file

    Return value:
    None
    '''

    with open(infile1, 'r') as file:
        content1 = file.readlines()

    with open(infile2, 'r') as file:
        content2 = file.readlines()

    all_content = sorted(content1 + content2)

    out = open(outfile, 'w')
    last_name = ''
    total = 0

    for line in all_content:
        split_line = line.split(',')
        name = split_line[0]
        count = int(split_line[1].strip())

        if name == last_name:
            total += count
        else:
            if last_name != '':
                out.write(last_name + ',' + str(total) + '\n')
            last_name = name
            total = count

    out.write(last_name + ',' + str(total) + '\n')
    out.close()


    
if __name__ == "__main__":
    combine_names('shortM.csv', 'shortF.csv', 'shortC.csv')
    combine_names('1960F.csv', '1960M.csv', '1960C.csv')
