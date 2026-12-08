arr = ['Genowefa','Onufry', 'Celestyna', 'Alojzy', 'Pankracy']

names = ''
first_name = arr[0]
for i in range(len(arr)):
    space = arr[i] + " "
    names += space
name_list = first_name + " " + names
print(name_list)

most_count = 0
longest_name = ''
for nn in arr:
    for i in range(len(arr)):
        c = arr.count(nn)
        if c > most_count:
            most_count = c
            longest_name = arr[i]
print(longest_name)