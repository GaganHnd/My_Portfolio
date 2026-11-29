import json

OLD_ROLES_RAW = "AI & ML DEVELOPER / DATA ANALYST / PYTHON & RAG / API INTEGRATION / UI/UX DESIGNER"
NEW_ROLES_RAW = "AI & ML DEVELOPER / DATA ANALYST / SOFTWARE DEVELOPER / UI/UX DESIGNER"

OLD_ROLES_HTML = "AI &amp; ML DEVELOPER / DATA ANALYST / PYTHON &amp; RAG / API INTEGRATION / UI/UX DESIGNER"
NEW_ROLES_HTML = "AI &amp; ML DEVELOPER / DATA ANALYST / SOFTWARE DEVELOPER / UI/UX DESIGNER"

OLD_STATUS_PILL = '<span class="status-token status-accent">GH</span><span class="status-sep">/</span><span class="status-token">AI</span><span class="status-sep">/</span><span class="status-token">DATA</span><span class="status-sep">/</span><span class="status-token">DESIGN</span>'
NEW_STATUS_PILL = '<span class="status-token status-accent">GH</span><span class="status-sep">/</span><span class="status-token">AI</span><span class="status-sep">/</span><span class="status-token">DATA</span><span class="status-sep">/</span><span class="status-token">SOFTWARE</span><span class="status-sep">/</span><span class="status-token">DESIGN</span>'

# 1. Update shared-lib.Uvw1fx-h.mjs
mjs_path = 'framerusercontent.com/sites/4XPTsHoz529ZH0PtrkfzIR/shared-lib.Uvw1fx-h.mjs'
with open(mjs_path, 'r', encoding='utf-8') as f:
    mjs = f.read()

assert f'children:`{OLD_ROLES_RAW}`' in mjs, "OLD_ROLES_RAW not found in shared-lib"
mjs = mjs.replace(f'children:`{OLD_ROLES_RAW}`', f'children:`{NEW_ROLES_RAW}`')

with open(mjs_path, 'w', encoding='utf-8') as f:
    f.write(mjs)
print("Updated shared-lib.Uvw1fx-h.mjs")


# 2. Update index.html and navigate-emails-151260.framer.app/index.html
def update_html(path):
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    assert OLD_ROLES_HTML in html, f"OLD_ROLES_HTML not found in {path}"
    html = html.replace(OLD_ROLES_HTML, NEW_ROLES_HTML)

    assert OLD_STATUS_PILL in html, f"OLD_STATUS_PILL not found in {path}"
    count = html.count(OLD_STATUS_PILL)
    print(f"Found {count} occurrences of OLD_STATUS_PILL in {path}")
    html = html.replace(OLD_STATUS_PILL, NEW_STATUS_PILL)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Updated {path}")

update_html('index.html')
update_html('navigate-emails-151260.framer.app/index.html')


# 3. Update searchIndex-QDcwQi9LHEs2.json
search_path = 'framerusercontent.com/sites/4XPTsHoz529ZH0PtrkfzIR/searchIndex-QDcwQi9LHEs2.json'
with open(search_path, 'r', encoding='utf-8') as f:
    sj = json.load(f)

updated_sj = False
for k, v in sj.items():
    if "p" in v:
        for idx, p_text in enumerate(v["p"]):
            if OLD_ROLES_RAW in p_text:
                v["p"][idx] = p_text.replace(OLD_ROLES_RAW, NEW_ROLES_RAW)
                updated_sj = True

if updated_sj:
    with open(search_path, 'w', encoding='utf-8') as f:
        json.dump(sj, f, ensure_ascii=False)
    print("Updated searchIndex-QDcwQi9LHEs2.json")
else:
    print("Warning: OLD_ROLES_RAW not found in searchIndex")
