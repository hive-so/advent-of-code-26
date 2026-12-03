import heapq
# id_list = []

# with open("test.txt", "r") as file:
#     for line in file:
#         id_list.append(line.strip())

id_list = {}

with open("test.txt", "r") as file:
    for line in file:
        sLine = line.strip()
        if sLine in id_list:
            id_list[sLine] += 1
        else:
            id_list[sLine] = 1



heap = list((v, k) for k, v in id_list.items())

heapq.heapify_max(heap)

first = heapq.heappop_max(heap)
second = heapq.heappop_max(heap)
third = heapq.heappop_max(heap)

print(first)
print(second)
print(third)

id1 = int(first[1])
id2 = int(second[1])
id3 = int(third[1])

product = id1 * id2 * id3

print(product)