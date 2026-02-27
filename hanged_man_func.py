import string

words_list = ['mountain', 'treasure', 'machine', 'whispering', 'eternity', 'reflection', 
              'achievement', 'lightning', 'secret', 'environment', 'shepherd', 'confusion',
              'grave', 'promise', 'honour', 'reward', 'temple', 'distance', 'eagle', 'saturn',
              'finger', 'belief', 'crystal', 'fashion', 'direction', 'captain', 'moment', 'imp',
              'permission', 'logic', 'analysis', 'password', 'english', 'equalizer', 'simulation',
              'emotion', 'battle', 'expression', 'scissors', 'trousers', 'glasses', 'department',
              'dictionary', 'chemistry', 'induction', 'detail', 'widow', 'wealth', 'health',
              'disaster', 'volcano', 'poverty', 'limitation', 'perfect', 'intelligence',
              'failure', 'ignorance', 'destination', 'source', 'resort', 'satisfaction',
              'frequency', 'selection', 'substitution', 'kingdom', 'pattern', 'management',
              'situation', 'multiply', 'treatment', 'dollar', 'intuition', 'chapter', 'magnet']
randomword = ""
remain_char = string.ascii_lowercase
usedchar_list = []
secword = ""
count = 0

def ranword():

    import secrets
    global randomword

    randomword = secrets.choice(words_list)
    return randomword

def hidden_word():

    global secword
    for _ in range (len(randomword)):
        secword += "_"
    return secword

def check_input(inchar:str):

    if (len(inchar) == 1 and 
        inchar.isalpha()):
        return True

def countletter(chlen):

    if check_input(chlen) == True:
        counter = randomword.count(chlen)
        if counter > 0:
            return True
        else:
            return False
    else:
        return "not a char!"
    
def used_letters(char):

    global usedchar_list
    if char not in usedchar_list:
        usedchar_list.append(char)
        remaning_letters(char)

def remaning_letters(char):

    global remain_char
    remain_char = remain_char.replace(char, "")

def char_exsists(char):

    global secword
    global count
    secword = list(secword)
    if check_input(char) == True and countletter(char) == True:
        for i in range(len(randomword)):
            if randomword[i] == char:
                secword[i] = char
    else:
        count += 1
    secword = ''.join(secword)

def print_hangman(wrong_guesses):

    stages = [
        """
           --------
           |      
           |      
           |    
           |      
           |
        """,
        """
           --------
           |      |
           |      
           |    
           |      
           |
        """,
        """
           --------
           |      |
           |      O
           |    
           |      
           |
        """,
        """
           --------
           |      |
           |      O
           |      |
           |      
           |
        """,
        """
           --------
           |      |
           |      O
           |     /|\\
           |     / \\
           |
        """
    ]
    return stages[wrong_guesses]  