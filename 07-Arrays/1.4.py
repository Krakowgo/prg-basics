###
# Prints some array elements
#
arr = [2, 3, 7, 5, 4]

print(arr)
print('Number of elements', len(arr))
print('First value', arr[0])
print('Second value', arr[1])
print('last value', arr[-1])
print('last value', arr[4])
print('sum', arr[0] + arr[-1])
print('Middle', arr[len(arr) // 2])

for i in arr:
    print(i, end=' ')
