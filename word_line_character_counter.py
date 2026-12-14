with open("sample.txt", "w") as file:
    file.write("Python is easy.\n")
    file.write("Python is powerful.\n")
    file.write("I'm learning Python.")

#read the file
with open("sample.txt", "r") as file:
    text = file.read()

words = len(text.split())
lines = len(text.splitlines())
characters = len(text)

print("Number of words:", words)
print("Number of lines:", lines)
print("Number of characters:", characters)