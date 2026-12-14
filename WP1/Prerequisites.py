#Linear Search

# import random

# def cari_angka(daftar, target):
#     for index in range(len(daftar)):
#         if daftar[index] == target:
#             return index
#     return -1

# # angkaList = [random.randint(1,10) for _ in range(10)]
# angkaList = random.sample(range(1,11),10)

# print(angkaList)
# print(cari_angka(angkaList, 7))

#//==//==//==#//==//==//==#//==//==//==#//==//==//==#//==//==//==

#Bubble Sort

def B_sort(angka):
    n = len(angka)
    for spin in range(n-1):
        for i in range(n-1-spin):
            if angka[i] > angka [i+1]:
                angka[i], angka[i+1] = angka[i + 1], angka[i]
    return angka

print(B_sort([7,2,5,1]))