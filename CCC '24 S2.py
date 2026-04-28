def alternate_light_and_heavy(string):
    letter_counts = {}
    previous_type = None

    for letter in string:
        if letter in letter_counts:
            letter_counts[letter] += 1
        else:
            letter_counts[letter] = 1

    for letter in string:
        current_type = "heavy" if letter_counts[letter] > 1 else "light"

        if previous_type is not None and current_type == previous_type:
            return "F"
        
        previous_type = current_type

    return "T"
r,c = [int(i) for i in input().split()]
for i in range(r):
    print(alternate_light_and_heavy(input()))