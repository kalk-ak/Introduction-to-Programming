import copy
data1 = [[6, 3, 5], [9, 2, 0, 1]] 
data2 = data1 
data3 = data1[:]
data4 = copy.deepcopy(data1)

if __name__ == '__main__':
    data1.append([10, 4])
    data1[0].append(7)
    print(data2) #Should output [[6, 3, 5, 7], [9, 2, 0, 1], [10, 4]]
    print(data3) #Should output [[6, 3, 5, 7], [9, 2, 0, 1]]
    print(data4) #Should output [[6, 3, 5], [9, 2, 0, 1]]
'''

'''
int()
def get_maxes(nested_list):
    list_of_max = []
    for i in nested_list:
        if i == []:
            list_of_max.append(0)
        else:
            list_of_max.append(max(i))
    return list_of_max

print(get_maxes([[-20, -10, -2, -4, -5], [4], [8, -25, 10], []]))

phrase = 'Someday I will have three goats, six horses, and nine llamas.'

3	# Replace English with Spanish.
phrase = phrase.replace('one', 'uno')
print('Translation:', phrase, '\n')
phrase = phrase.replace('two', 'dos')
print('Translation:', phrase, '\n')
phrase = phrase.replace('three', 'tres')
print('Translation:', phrase, '\n')
phrase = phrase.replace('four', 'cuatro')
print('Translation:', phrase, '\n')
phrase = phrase.replace('five', 'cinco')
print('Translation:', phrase, '\n')
phrase = phrase.replace('six', 'seis')
print('Translation:', phrase, '\n')
phrase = phrase.replace('seven', 'siete')
print('Translation:', phrase, '\n')
phrase = phrase.replace('eight', 'ocho')
print('Translation:', phrase, '\n')
phrase = phrase.replace('nine', 'nueve')
print('Translation:', phrase, '\n')






my_string = '   tHe bat hit the wall    l'

print((my_string.strip()).title(), '\n')
print(my_string)

print(my_string.split())

my_string = 'This is a \n \'normal\' string\n'
my_raw_string = 'This is a \n \'raw\' string \\'

print(my_string)
print(my_raw_string)

