"""
Exercise 4 -- Phone Contact Deduplicator
INSTRUCTOR REFERENCE SOLUTION (placeholder data -- for grading/answer-key use only)
"""

contacts = [
    "My world mom💕", "Adaeze", "Bisi😍", "Chika", "Emeka",
    "Femi", "Grace", "My dad❤️", "My uncle", "Joy",
    "Grandma😊", "Lawal😒", "Maryam", "Nneka", "Olu",
    "tunde ", "ADAEZE", " Chioma😁", "emeka ", "grace ",
]

print(f"Original contact count: {len(contacts)}")

cleaned = []
seen = set()
duplicates = []

for name in contacts:
    normalized = name.strip().lower()
    if normalized in seen:
        duplicates.append(name)
    else:
        seen.add(normalized)
        cleaned.append(name.strip().title())

print("\n===== CLEANED CONTACT LIST =====")
for name in sorted(cleaned):
    print(f"  - {name}")
print(f"\nUnique contacts: {len(cleaned)}")

print("\n===== DUPLICATE REPORT =====")
if duplicates:
    for d in duplicates:
        print(f"  - '{d}' is a duplicate (normalized form: '{d.strip().lower()}')")
else:
    print("  No duplicates found.")
print(f"Total duplicates removed: {len(duplicates)}")