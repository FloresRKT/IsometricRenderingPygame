def transpose(arr, clockwise=False):
    for y in range(len(arr)):
        for x in range(y, len(arr[y])):
            if x == y:
                continue
            else:
                temp = arr[y][x]
                arr[y][x] = arr[x][y]
                arr[x][y] = temp
    if clockwise:
        for y in range(len(arr)):
            for x in range(len(arr[0])//2):
                temp = arr[y][x]
                arr[y][x] = arr[y][len(arr[0])-1-x]
                arr[y][len(arr[0])-1-x] = temp
    else:
        for x in range(len(arr[0])):
            for y in range(len(arr)//2):
                temp = arr[y][x]
                arr[y][x] = arr[len(arr[0])-1-y][x]
                arr[len(arr[0])-1-y][x] = temp

arr = [
    ['1','2','3','4'],
    ['5','6','7','8'],
    ['9','A','B','C'],
    ['D','E','F','G']
]

transpose(arr, True)

for y in range(len(arr)):
    print(arr[y])
print()

""" transpose(arr, clockwise=True)

for y in range(len(arr)):
    print(arr[y]) """