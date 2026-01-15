
text = 'aaaalllellluuuuja'
counter = 0
samogloski = 'aeiouyAEIOUY'
for l in text:
    if l in samogloski:
        counter += 1
print(f"samogloski : {counter}")