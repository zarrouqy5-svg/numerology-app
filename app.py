name = "HAMZAZARROUQY"
pythagorean = {
    'A': 1, 'J': 1, 'S': 1,
    'B': 2, 'K': 2, 'T': 2,
    'C': 3, 'L': 3, 'U': 3,
    'D': 4, 'M': 4, 'V': 4,
    'E': 5, 'N': 5, 'W': 5,
    'F': 6, 'O': 6, 'X': 6,
    'G': 7, 'P': 7, 'Y': 7,
    'H': 8, 'Q': 8, 'Z': 8,
    'I': 9, 'R': 9
}

vowels = {'A', 'E', 'I', 'O', 'U'}

total_sum = sum(pythagorean[c] for c in name)
vowel_sum = sum(pythagorean[c] for c in name if c in vowels)
consonant_sum = sum(pythagorean[c] for c in name if c not in vowels)

def reduce_num(n):
    while n > 9 and n not in (11, 22, 33):
        n = sum(int(d) for d in str(n))
    return n

print(f"Total: {total_sum} -> {reduce_num(total_sum)}")
print(f"Vowels: {vowel_sum} -> {reduce_num(vowel_sum)}")
print(f"Consonants: {consonant_sum} -> {reduce_num(consonant_sum)}")
print([(c, pythagorean[c]) for c in name])




raw_name = input("أدخل الاسم الكامل: ")
name = "".join(c for c in raw_name.upper() if c in pythagorean)
