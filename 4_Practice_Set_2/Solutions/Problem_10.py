s = input("Enter string S: ")
n = int(input("Enter N: "))

candidates = []
for i in range(n):
    candidate = input(f"Enter candidate {i + 1}: ")
    candidates.append(candidate)

all_cyclic_forms = set()
all_cyclic_forms.add(s)

for candidate in candidates:
    all_cyclic_forms.add(candidate)
    
    is_match = False
    rotation_amount = -1
    
    # Check if lengths match
    if len(candidate) != len(s):
        print("No match")
        continue
    
    # Try all rotations
    for rotation in range(len(s)):
        # Rotate s by rotation positions
        rotated = s[rotation:] + s[:rotation]
        
        if rotated == candidate:
            is_match = True
            rotation_amount = rotation
            break
    
    if is_match:
        print(f"Match: rotation {rotation_amount}")
        
        # Add all rotations of this candidate to cyclic forms
        for r in range(len(candidate)):
            rotated = candidate[r:] + candidate[:r]
            all_cyclic_forms.add(rotated)
    else:
        print("No match")

print(f"Unique cyclic forms: {len(all_cyclic_forms)}")