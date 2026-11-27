# Class List Manager - Group 2
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]

# ===== Each student adds her function BELOW this line =====
# Written by: Hadeel Alrabiah (task 8)
def remove_duplicates(names):
    unique_names = []                  # variable: a new empty list
    for name in names:                 # loop: check every name in the list
        if name not in unique_names:   # if: the name is not in the new list yet
            unique_names.append(name)  # add the name to the new list
    return unique_names


# ===== Each student adds her function ABOVE this line =====

def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    # Each student calls her function here, for example:
    # print("Number of names:", count_names(names))
    print("Names without duplicates:", remove_duplicates(names))
main()

# Class List Manager - Group __
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]

# ===== Each student adds her function BELOW this line =====

# Written by: Noura Alobaid (task 3)
def sort_names(names):
    return sorted(names)

def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    # Each student calls her function here, for example:
    # print("Number of names:", count_names(names))
    print("Sorted names:", sort_names(names))

main()
