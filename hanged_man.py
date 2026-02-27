# import hangman.hanged_man_func as hanged_man_func
import hanged_man_func

print("welcome!\nenter one letter at time!!")
hanged_man_func.ranword()
hanged_man_func.hidden_word()
while True:
    print(hanged_man_func.randomword)
    print(hanged_man_func.secword)
    char = input("enter a letter: ")[0]
    hanged_man_func.used_letters(char)
    print(f"used letters: {hanged_man_func.usedchar_list}")
    print(f"remening letters: {hanged_man_func.remain_char}")
    hanged_man_func.char_exsists(char)
    print(hanged_man_func.print_hangman(hanged_man_func.count))