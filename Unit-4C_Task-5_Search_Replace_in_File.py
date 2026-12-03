#program that copies the content of sample.txt into copy.txt
filename = "sample.txt"
old_word = "Python"
new_word = "Java"

with open("D:\\python\\unit 4 tasks\\"+ filename, "r") as file:
    content = file.read()

updated = content.replace(old_word, new_word)

with open(filename, "w") as file:
    file.write(updated)

print("Replaced", old_word, "with", new_word)