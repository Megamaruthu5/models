
#!/usr/bin/env python3

def merge_lists(list1, list2):
    merged = []
    i = 0
    j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    while i < len(list1):
        merged.append(list1[i])
        i += 1

    while j < len(list2):
        merged.append(list2[j])
        j += 1

    return merged

list1 = list(map(int, input("Enter sorted list 1: ").split()))
list2 = list(map(int, input("Enter sorted list 2: ").split()))

result = merge_lists(list1, list2)

print("Merged Sorted List:", result)

