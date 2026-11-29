import json

NEW_HEADLINE_PART1 = "I BUILD INTELLIGENT SYSTEMS. "
NEW_HEADLINE_PART2 = "I TURN DATA INTO INSIGHTS."
NEW_BIO = "I'm a Computer Science & Business Systems graduate passionate about AI/ML, Data Analytics and Software Development. I enjoy turning ideas into practical solutions — from building AI-powered applications and Python-based ML models to developing API integrations and interactive data dashboards. With an eye for clean UI/UX, I bring together technical problem-solving and thoughtful design to create meaningful digital experiences."

# 1. Update shared-lib.Uvw1fx-h.mjs
mjs_path = 'framerusercontent.com/sites/4XPTsHoz529ZH0PtrkfzIR/shared-lib.Uvw1fx-h.mjs'
with open(mjs_path, 'r', encoding='utf-8') as f:
    mjs_content = f.read()

# Headline in mjs
old_mjs_head1 = 'children:`I DON’T JUST DESIGN INTERFACES. `'
old_mjs_head2 = 'children:`I ENGINEER INTELLIGENT SYSTEMS.`'
assert old_mjs_head1 in mjs_content, "old_mjs_head1 not found"
assert old_mjs_head2 in mjs_content, "old_mjs_head2 not found"

mjs_content = mjs_content.replace(old_mjs_head1, f'children:`{NEW_HEADLINE_PART1}`')
mjs_content = mjs_content.replace(old_mjs_head2, f'children:`{NEW_HEADLINE_PART2}`')

# Bio in mjs
old_bio_mjs = 'children:`Gagan Handral is a Computer Science & Business Systems graduate and AI/Data developer who bridges technical engineering with clean UI/UX — building RAG-powered applications, Python ML pipelines, API integrations, and interactive analytics dashboards.`'
assert old_bio_mjs in mjs_content, "old_bio_mjs not found"

new_bio_mjs = f'children:`{NEW_BIO}`'
mjs_content = mjs_content.replace(old_bio_mjs, new_bio_mjs)

with open(mjs_path, 'w', encoding='utf-8') as f:
    f.write(mjs_content)
print("Updated shared-lib.Uvw1fx-h.mjs")


# 2. Update index.html and navigate-emails-151260.framer.app/index.html
def update_html(path):
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()
    
    # Static spans for Part 1
    # Original:
    # <span style="display:inline-block;opacity:0.001;filter:blur(8px);transform:translateX(0px) translateY(60px) scale(1) rotate(0deg) skewX(0deg) skewY(0deg)">I</span> <span style="display:inline-block;opacity:0.001;filter:blur(8px);transform:translateX(0px) translateY(60px) scale(1) rotate(0deg) skewX(0deg) skewY(0deg)">DON’T</span> <span style="display:inline-block;opacity:0.001;filter:blur(8px);transform:translateX(0px) translateY(60px) scale(1) rotate(0deg) skewX(0deg) skewY(0deg)">JUST</span> <span style="display:inline-block;opacity:0.001;filter:blur(8px);transform:translateX(0px) translateY(60px) scale(1) rotate(0deg) skewX(0deg) skewY(0deg)">DESIGN</span> <span style="display:inline-block;opacity:0.001;filter:blur(8px);transform:translateX(0px) translateY(60px) scale(1) rotate(0deg) skewX(0deg) skewY(0deg)">INTERFACES.</span> <span style="display:inline-block;opacity:0.001;filter:blur(8px);transform:translateX(0px) translateY(60px) scale(1) rotate(0deg) skewX(0deg) skewY(0deg)"></span>
    span_style = 'display:inline-block;opacity:0.001;filter:blur(8px);transform:translateX(0px) translateY(60px) scale(1) rotate(0deg) skewX(0deg) skewY(0deg)'
    
    old_part1_html = (
        f'<span style="{span_style}">I</span> '
        f'<span style="{span_style}">DON’T</span> '
        f'<span style="{span_style}">JUST</span> '
        f'<span style="{span_style}">DESIGN</span> '
        f'<span style="{span_style}">INTERFACES.</span> '
        f'<span style="{span_style}"></span>'
    )
    new_part1_words = ["I", "BUILD", "INTELLIGENT", "SYSTEMS."]
    new_part1_html = ' '.join([f'<span style="{span_style}">{w}</span>' for w in new_part1_words]) + f' <span style="{span_style}"></span>'
    
    assert old_part1_html in html, f"old_part1_html not found in {path}"
    html = html.replace(old_part1_html, new_part1_html)
    
    # Static spans for Part 2
    # Original:
    # <span style="{span_style}">I</span> <span style="{span_style}">ENGINEER</span> <span style="{span_style}">INTELLIGENT</span> <span style="{span_style}">SYSTEMS.</span>
    old_part2_html = (
        f'<span style="{span_style}">I</span> '
        f'<span style="{span_style}">ENGINEER</span> '
        f'<span style="{span_style}">INTELLIGENT</span> '
        f'<span style="{span_style}">SYSTEMS.</span>'
    )
    new_part2_words = ["I", "TURN", "DATA", "INTO", "INSIGHTS."]
    new_part2_html = ' '.join([f'<span style="{span_style}">{w}</span>' for w in new_part2_words])
    
    assert old_part2_html in html, f"old_part2_html not found in {path}"
    html = html.replace(old_part2_html, new_part2_html)
    
    # Bio paragraph in HTML
    old_bio_html = 'Gagan Handral is a Computer Science &amp; Business Systems graduate and AI/Data developer who bridges technical engineering with clean UI/UX — building RAG-powered applications, Python ML pipelines, API integrations, and interactive analytics dashboards.'
    new_bio_html = 'I&#39;m a Computer Science &amp; Business Systems graduate passionate about AI/ML, Data Analytics and Software Development. I enjoy turning ideas into practical solutions — from building AI-powered applications and Python-based ML models to developing API integrations and interactive data dashboards. With an eye for clean UI/UX, I bring together technical problem-solving and thoughtful design to create meaningful digital experiences.'
    
    assert old_bio_html in html, f"old_bio_html not found in {path}"
    html = html.replace(old_bio_html, new_bio_html)
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Updated {path}")

update_html('index.html')
update_html('navigate-emails-151260.framer.app/index.html')


# 3. Update searchIndex-QDcwQi9LHEs2.json
search_path = 'framerusercontent.com/sites/4XPTsHoz529ZH0PtrkfzIR/searchIndex-QDcwQi9LHEs2.json'
with open(search_path, 'r', encoding='utf-8') as f:
    search_json = json.load(f)

old_h2 = "I DON’T JUST DESIGN INTERFACES. I ENGINEER INTELLIGENT SYSTEMS."
new_h2 = "I BUILD INTELLIGENT SYSTEMS. I TURN DATA INTO INSIGHTS."

for item in search_json:
    if "h2" in item and old_h2 in item["h2"]:
        item["h2"] = [new_h2 if x == old_h2 else x for x in item["h2"]]
        print("Updated h2 in searchIndex")
    if "p" in item:
        item["p"] = [NEW_BIO if "bridges technical engineering" in x else x for x in item["p"]]
        print("Updated p in searchIndex")

with open(search_path, 'w', encoding='utf-8') as f:
    json.dump(search_json, f, ensure_ascii=False)
print("Updated searchIndex-QDcwQi9LHEs2.json")
