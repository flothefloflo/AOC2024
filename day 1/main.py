from typing import List

with open('input.txt') as file:
    lines : List[str] = file.readlines()
    # lines = file.read() gives one string


#go from left to right and right to left------------------

# numbers=[]
# sm=0
#
# for line in lines:
#     for char in line:
#         if char.isnumeric():
#             left = char
#             break
#     for i in range(len(line)-1,-1,-1):
#         if line[i].isnumeric():
#             right = line[i]
#             break
#     numbers.append(str(left)+str(right))
#
# print(numbers)
#
# for i in numbers:
#     sm += int(i)
#
# print(sm)

#make array--------------------------------

a = []

for line in lines:
    b = []
    for char in line:
        if char.isnumeric():
            b.append(char)
    a.append(b)
sm=0
for b in a:
    sm += int(b[0]+b[-1])

print(sm)