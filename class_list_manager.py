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

# Written by: Noura Alobaid (task 3)
def sort_names(names):
    return sorted(names)

# Written by: Khulud Aluthayh (task 1)
def count_names(names):
    return len(names)
# ===== Each student adds her function ABOVE this line =====

    
def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    # Each student calls her function here, for example:
    # print("Number of names:", count_names(names))
    print("Names without duplicates:", remove_duplicates(names))
    print("Names in alphabetical order:", sort_names(names))
    print("Number of names:", count_names(names))
main()
#written by fahdah alqahtani
def count_vowels(name):
  count = 0
  vowels = "aeiouAEIOU"

  for char in name:
    if char in vowels:
      count += 1

  return count


def main():
  sample_name = "Fahdah"
  vowels_count = count_vowels(sample_name)
  print(f"Number of vowels in {sample_name}: {vowels_count}")
