with open('index.html') as f:
    html = f.read()

# Entry 0 in HTML
s0 = html.find('<div class="framer-h0r0di" data-framer-name="tl-c-0">')
e0 = html.find('</div></div><div class="framer-k237qi"', s0) + 6

print("HTML Entry 0:", html[s0:e0])

# Entry 1 in HTML
s1 = html.find('<div class="framer-9uq03i" data-framer-name="tl-c-1">')
e1 = html.find('</div></div><div class="framer-mmnmw2"', s1) + 6

print("\nHTML Entry 1:", html[s1:e1])

# Entry 2 in HTML
s2 = html.find('<div class="framer-8mxdjo" data-framer-name="tl-c-2">')
e2 = html.find('</div></div></div></section>', s2) + 6

print("\nHTML Entry 2:", html[s2:e2])
