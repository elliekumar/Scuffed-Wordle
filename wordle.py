import random as r
print("----WORLDE----")
rand=r.randint(0,4)
word = []
words = ['RIZZY', 'HELLO', 'RAISE', 'GYATT', 'STARS']
lolol = words[rand]
attempts = 6
for i in lolol:
    word.append(i)

print(word)

while attempts > 0:
    a=input("\nEnter your word: \n")
    if len(a) == 5:
        our_word = []
        for i in a:
            our_word.append(i)

        if our_word == word:
            print("🟩🟩🟩🟩🟩")
            print("You got it!")
            break
        else:
            for i in range(0,5):
                if our_word[i] == word[i]:
                    print("🟩",end='')
                elif our_word[i] in word:
                    print("🟨",end='')
                else:
                    print("🟥",end='')
        attempts -= 1
    else:
        print("Enter valid word length")
print("")
if attempts == 0:
    print("You Lost!")
