print("homework")
task = int(input("Выберите задание из дз: "))
if task == 1:
    words = input("Введите текст: ")
    chars = list(words)
    nor_chars = []
    for character in chars:
        if character == " " or character == "," or character == ".":
            pass
        else:
            nor_chars.append(character)
    rev_chars = nor_chars.copy()
    rev_chars.reverse()
    if nor_chars == rev_chars:
        print("Палендром")
    else:
        print("Не палендром")
    print(nor_chars)
    print(rev_chars)
elif task == 2:
    words = input("Введите текст: ")
    biggies = input("Введите зарезервированные слова через пробел: ")

    words_list = words.split()
    biggies_list= biggies.lower().split()

    end = []
    for word in words_list:
        if word.strip("-—.,!?;:\"'()").lower() in biggies_list:
            end.append(word.upper())
        else:
            end.append(word)

    print(" ".join(end))
elif task == 3:
    predloj = "Есть некоторый текст... Посчитайте в этом тексте количество предложений и выведите на экран полученный результат. Текст?"
    text = list(predloj)
    end_marks = [".", "!", "?"]
    count = 0
    end = 0
    for char in text:
        if char in end_marks:
            if end == 0:
                count += 1
                end = 1
        else:
            end = 0
    print("Количество предложений:", count)
else:
    print("Unknown task")