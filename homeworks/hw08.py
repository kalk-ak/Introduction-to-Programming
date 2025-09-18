def complement(dna_str):
    '''
    Purpose:
        find the complement pair of a DNA strand.

    Parameter:
        dna_str: a single pair of DNA strand.(str)
    
    Return Value:
        The complement DNA stand of the one passed down as an argument.(str)
    '''
    complement_strand = ''
    for base in dna_str:
        if base == 'A':
            complement_strand += 'T'
        elif base == 'T':
            complement_strand += 'A'
        elif base == 'C':
            complement_strand += 'G'
        elif base == 'G':
            complement_strand += 'C'
    return complement_strand

if __name__ == '__main__':
    print(complement('AGCTTTCATTCTGA')) #Should output TCGAAAGTAAGACT
    print(complement('GATTACA')) #Should output CTAATGT


def correct_word(text):
  '''
  Purpose: Corrects a single incorrect letter in a given word
  Parameter(s):
      text: (str) A string of lowercase letters representing the
      English word we want to correct.
  Return Value:
      (str) A word that’s at most one letter away from the given
      text, if one can be found in words.txt.  Or '???' if not.
  '''
  fp = open('words.txt')
  common_words = fp.read().split()
  fp.close()
  if text in common_words:
    return text
  else:
    for word in common_words:
      correct = 0
      if len(word) == len(text):
        for i in range(len(word)):
          if word[i] == text[i]:
            correct += 1
            if correct == len(word) - 1:
              return word
              
    return '???'

if __name__ == '__main__':
    print(correct_word('then')) #Should output then
    print(correct_word('pat')) #Should output put
    print(correct_word('supposes')) #Should output supposed
    print(correct_word('chi')) #Should output ???




def correct_all(sentence):
    """
    Purpose:
    Corrects the words in a given sentence.
    
    Parameters:
    sentence: The input sentence with possibly incorrect words.(str)

    Returns:
    The corrected sentence. (str)
    """
    words = sentence.split()
   
    first_word = correct_word(words[0].lower()).capitalize()
    words[0] = first_word
    
    for i in range(1, len(words) - 1):
        words[i] = correct_word(words[i])
    last_word = correct_word(words[-1][:-1]) + '.'
    words[-1] = last_word
    return ' '.join(words)





if __name__ == '__main__':
    #Should output You shall not pass.
    print(correct_all('Bou shale net mass.'))

    #Should output ??? of these ??? ??? ???.
    print(correct_all('Alll sf tgese wrds haev typos.'))
    
    #Should output More words not thus time they had be fixed.
    print(correct_all('More sords bot thus timm whey cad be foxed.'))

def correct_word2(text):
  '''
  Purpose: Corrects a single incorrect letter in a given word
  Parameter(s):
      text: (str) A string of lowercase letters representing the
      English word we want to correct.
  Return Value:
      (str) A word that’s at most one letter away from the given
      text, if one can be found in words.txt.  Or '???' if not.
  '''
  fp = open('words.txt')
  common_words = fp.read().split()
  fp.close()
  if text in common_words:
    return text
  else:
    for word in common_words:
      correct = 0
      if len(word) == len(text):
        for i in range(len(word)):
          if word[i] == text[i]:
            correct += 1
            if correct == len(word) - 1:
              return word
              
    return '???'

if __name__ == '__main__':
    print(correct_word('then')) #Should output then
    print(correct_word('pat')) #Should output put
    print(correct_word('supposes')) #Should output supposed
    print(correct_word('chi')) #Should output ???




def correct_all2(sentence):
    """
    Purpose:
    Corrects the words in a given sentence.
    
    Parameters:
    sentence: The input sentence with possibly incorrect words.(str)

    Returns:
    The corrected sentence. (str)
    """
    words = sentence.split()
   
    first_word = correct_word2(words[0].lower()).capitalize()
    words[0] = first_word
    
    for i in range(1, len(words) - 1):
        words[i] = correct_word2(words[i])
    last_word = correct_word2(words[-1][:-1]) + '.'
    words[-1] = last_word
    return ' '.join(words)