LINE = "I changed it after my cat walked on the keyboard, so now my password is either 'qwerty' or a 14-character paw print."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
