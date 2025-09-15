import re

text = "Contact us at support@example.com or sales@company.org for more info."
emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
print(f"Extracted Emails: {emails}")

date1 = "2023-12-25"
date2 = "2023/12/25"

pattern = r'^\d{4}-\d{2}-\d{2}$'
print(f"Is '{date1}' a valid date? {bool(re.match(pattern, date1))}")
print(f"Is '{date2}' a valid date? {bool(re.match(pattern, date2))}")

sentence = "The old house is a very old landmark."
new_sentence = re.sub(r'\b(old)\b', 'new', sentence)
print(f"Original: {sentence}")
print(f"Replaced: {new_sentence}")

