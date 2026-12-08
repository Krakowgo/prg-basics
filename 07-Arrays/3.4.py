arr = [-15, 8, -31, 47, -2, 19]

min = 999
max = -999

for i in arr:
    if i > max:
        max = i
    print(max)
        

for j in arr:
    if j < min:
        min = j

print(min)
print(max)