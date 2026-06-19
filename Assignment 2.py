"""
Exercise 8 -- The Vowel DNA Test
INSTRUCTOR REFERENCE SOLUTION (placeholder data -- for grading/answer-key use only)
"""

my_name = "Arukwe Ruth Chioma"
mothers_name = "Arukwe Ngozi"
street = "No 47 Aba Road, Umuahia"

combined = my_name + mothers_name + street
no_spaces = combined.replace(" ", "")
lower_version = no_spaces.lower()

total_chars = len(no_spaces)
unique_letters = set(lower_version)

vowels = set("aeiou")
vowel_count = sum(1 for ch in lower_version if ch in vowels)
vowel_percentage = (vowel_count / total_chars) * 100

letter_counts = {}
for ch in lower_version:
    letter_counts[ch] = letter_counts.get(ch, 0) + 1
most_repeated = max(letter_counts, key=letter_counts.get)

has_all_vowels = vowels.issubset(unique_letters)

print("===== VOWEL DNA REPORT =====")
print(f"Combined string          : {combined}")
print(f"Total characters (no sp) : {total_chars}")
print(f"Unique letters           : {sorted(unique_letters)}")
print(f"Vowel percentage         : {vowel_percentage:.1f}%")
print(f"Most repeated letter     : '{most_repeated}' ({letter_counts[most_repeated]} times)")
print(f"Contains all 5 vowels?   : {has_all_vowels}")