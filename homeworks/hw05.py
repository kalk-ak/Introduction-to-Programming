import random

#DO NOT EDIT THE decrypt FUNCTION
#You're not required to understand how this works, but I've provided
#documentation to give you a general idea.
def decrypt(data, password):
    '''
    Purpose:
      Check whether the password is correct for a given encrypted
      file, and print out the decrypted contents if it is.
    Input Parameter(s):
      data is a string, representing the contents of an encrypted file.
      password is a four letter lowercase string, representing the password
      used to encrypt/decrypt the file contents.
    Return Value:
      Returns True if the password is correct and the file contents
      were printed.  Returns False and prints nothing otherwise.
    '''

    total = 0
    for ltr in password:
        total += ord(ltr)
        total *= 123
    encoded_pwd = pow(total,2011,547120141)
    
    data = data.split('\n')
    if encoded_pwd == int(data[0]):
        i = 0
        out_msg = ''
        for ltr in data[1]:
            out_msg += chr((ord(ltr)-ord(password[i]))%28 +97)
            i = (i+1)%len(password)
        out_msg = out_msg.replace('{',' ').replace('|','.')
        print(out_msg)
        return True
    return False


# Problem A: Spooky Numbers
def spooky(val):
    '''
    Pupose: 
    Checks if the number passed as an argument is divisible 
    by any number from 10 to 31 inclusive.

    Parameter:
    val: the number that is being checked if it's divisible 
    by any number from 10 to 31 inclsuive. (int/float)

    Return Value:
    False if the argument passed is divisible by atleast one number from 10 to 31 inclusive. 
    True other wise.
    '''
    for i in range (10,32):
        if val % i == 0:
            return False
    else:
        return True
    
if __name__ == '__main__':
    print(spooky(35)) #Should output True
    print(spooky(31)) #Should output False
    print(spooky(1517)) #Should output True
    print(spooky(323)) #Should output False



# Problem B: Simulating a Sequence of Events
def five_heads():
    '''
    Purpose:
    simulute the amount of coin flips it woulld take to find the 
    probability of landing 5 heads in a row.

    Parameter:
    No parameter

    Return Value:
    The number of coin flips it took to land five heads.
    '''
    count = 0
    num_heads = 0
    while num_heads < 5:
        if random.randint(0,1) == 0:
            num_heads += 1
        else:
            num_heads = 0
        count += 1
    return count
    


# Problem C: Estimating Sequence Probabilities
def average_five(n):
    '''
    Purpose:
    calculate and return the average coin flips it would take to 
    land 5 heads in the row.

    Parameter:
    n: the number of times we repeat the coin flip simulations. (int)
    
    Return value:
    the average coin flips by repeating the simulation n times. (flaot)
    '''
    total = 0
    for i in range(n):
        total += five_heads()
    average = total / n
    return average
  
if __name__ == '__main__':
    print(average_five(1000))
    print(average_five(100000))
    print(average_five(100000))
  
        

# Problem D: Brute Force Password Cracking
def find_password(filename):
    '''
    Purpose:
      Given an encrypted file, tries every possible four letter lowercase
      password for that file until one works, and then returns the password.
    Input Parameter(s):
      filename is a string representing the name of the encrypted file.
      The file must be in the same folder as this script.
    Return Value:
      Returns the password that successfully decrypts the given file
    '''
    fp = open(filename)
    data = fp.read()
    fp.close()

    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    for i in alphabet:
        for j in alphabet:
            for x in alphabet:
                for y in alphabet:
                    password = i + j + x + y
                    if decrypt(data,password):
                        return password
    return False
    

if __name__ == '__main__':
    print(find_password('encrypted1.txt')) # Should output ford
    print()
    print(find_password('encrypted2.txt')) # Should output glad
    print()
    print(find_password('invalid.txt')) # Should output False
    print()
    print(find_password('encrypted3.txt')) # Should output pwnd
    print()
    print(find_password('encrypted4.txt')) # Should output will
