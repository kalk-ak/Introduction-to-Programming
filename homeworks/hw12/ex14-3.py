def many_loop(num_lst):
    for i in range(3):
        for j in range(3):		
            for x in num_lst:
                print(i+j*x)

def sum_indexes(num_lst):
    for i in range(len(num_lst)):
        for j in range(len(num_lst)):		
            print(i+j)
print("many_loop is O(n)")
print("sum_indexes is O(n**2)")