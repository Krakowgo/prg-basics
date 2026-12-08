arr = [15, 8, 31, 47, 2, 19]

sum = 0
count = 0

while count < len(arr):
    for i in arr:
        sum += i
        count += 1

avr = round(sum / len(arr))
print(avr)