import re

with open('framerusercontent.com/sites/4XPTsHoz529ZH0PtrkfzIR/shared-lib.Uvw1fx-h.mjs') as f:
    js = f.read()

# Let's inspect exact strings around tl-c-0, tl-c-1, tl-c-2
idx1 = js.find('"data-framer-name":`tl-c-0`')
idx2 = js.find('"data-framer-name":`tl-c-1`')
idx3 = js.find('"data-framer-name":`tl-c-2`')

print("idx1:", idx1, "idx2:", idx2, "idx3:", idx3)

# Print substring around idx1
print("\n--- tl-c-0 ---")
print(js[idx1-50:idx1+2000])
