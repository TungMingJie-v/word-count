class count:
    sentence = input('Enter word(s): ')
    length = sentence.count(' ') + 1
    print(f'There are {length} amount of words in the input.')
count()