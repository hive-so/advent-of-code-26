import heapq


id_list = {}

# with open("day1_input.txt", "r") as file:
#     for line in file:
#         if line in id_list:
#             id_list[line] += 1
#         else:
#             id_list[line] = 1

with open("day1_input.txt", "r") as file:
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

heapS = heap = list((v, k) for k, v in id_list.items())
heapq.heapify(heapS)

a = heapq.heappop(heapS)
b = heapq.heappop(heapS)
c = heapq.heappop(heapS)

print(a)
print(b)
print(c)

a1 = int(a[1])
b1 = int(b[1])
c1 = int(c[1])

p = a1 * b1 * c1
print(p)