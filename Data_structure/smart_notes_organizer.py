file = open("messy_notes.txt", "r")

preview = file.read(50)
print("Preview of notes:")
print(preview)

file.seek(0)

lines = file.readlines()

new_file = open("clean_notes.txt", "w")

for line in lines:
    if line.startswith("IMPORTANT:") or line.startswith("TODO:"):
        new_file.write(line)

file.close()
new_file.close()

print("Your notes have been organized successfully!")
