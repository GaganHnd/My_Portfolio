with open('framerusercontent.com/sites/4XPTsHoz529ZH0PtrkfzIR/shared-lib.Uvw1fx-h.mjs') as f:
    js = f.read()

idx1 = js.find('`Media Head`')
idx2 = js.find('`Business Management & Analytics Intern`')
idx3 = js.find('`Data Science & Analytics Intern`')
idx4 = js.find('`05 Toolkit`')

print("idx1 (Media Head):", idx1)
print("idx2 (Business Management):", idx2)
print("idx3 (Data Science):", idx3)
print("idx4 (05 Toolkit):", idx4)

print("\n--- ENTRY 1 (Media Head) ---")
print(js[idx1-200:idx2-100])

print("\n--- ENTRY 2 (Business Management) ---")
print(js[idx2-200:idx3-100])

print("\n--- ENTRY 3 (Data Science) ---")
print(js[idx3-200:idx4-100])
