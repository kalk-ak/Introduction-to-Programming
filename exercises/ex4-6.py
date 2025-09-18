def get_matching(word1, word2):
    word = ''
    for i in range (len(word1)):
        if word1[i] == word2[i]:
            word += word1[i]
    return word

if __name__  == '__main__':
    print(get_matching('stack', 'stock'))