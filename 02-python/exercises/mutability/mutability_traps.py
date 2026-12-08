
import copy


print("REFERENCE ALIASING")

list1 = [10, 20, 30]
list2 = list1

list2.append(40)

print("List 1:", list1)
print("List 2:", list2)



print("\nSHALLOW COPY")

original = [[1, 2], [3, 4]]
shallow = copy.copy(original)

shallow[0].append(99)

print("Original:", original)
print("Shallow:", shallow)



print("\nDEEP COPY")

original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)

deep[0].append(99)

print("Original:", original)
print("Deep:", deep)



print("\nDEFAULT ARGUMENT BUG")

def add_item_wrong(item, items=[]):
    items.append(item)
    return items

print(add_item_wrong("Apple"))
print(add_item_wrong("Banana"))



print("\nCORRECT DEFAULT ARGUMENT")

def add_item_correct(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items

print(add_item_correct("Apple"))
print(add_item_correct("Banana"))



print("\nLIST COMPREHENSION")

numbers = [1, 2, 3, 4, 5, 6]

squares = [n * n for n in numbers]
evens = [n for n in numbers if n % 2 == 0]

print("Squares:", squares)
print("Even numbers:", evens)
