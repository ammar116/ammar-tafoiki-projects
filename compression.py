file = input("Enter filename : ")

filename = file.split(".")[0]
with open(file, "r") as f:
    entry = f.read()

count = 0
cache = ""
output = ""
for i in entry:
    if not cache:
        cache = i
        count = 1
    elif cache == i:
        count += 1

    elif cache != i:
        output += f"{count if count > 1 else ""}{cache}"
        cache = i
        count = 1

output += f"{count}{cache}"

with open(f"{filename}_comp.txt", "w") as f:
    f.write(output)