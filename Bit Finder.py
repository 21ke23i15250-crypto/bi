num = int(input("Enter a number: "))
pos = int(input("Enter bit position: "))

bit = (num >> pos) & 1

print("Bit at position", pos, "is", bit)