# Script to fix the CSS and holographic-earth.js

# 1. Update index.html and navigate-emails-151260.framer.app/index.html
def fix_html(path):
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    # Old CSS in tech-archive-enhancements
    old_css_box = """.hud-label-box {
  position: absolute !important;
  top: 0 !important;
  left: 0 !important;"""

    new_css_box = """.hud-label-box {
  position: absolute !important;
  /* Removed static top/left !important so JS can dynamically position at end of leader line */"""

    assert old_css_box in html, f"old_css_box not found in {path}"
    html = html.replace(old_css_box, new_css_box)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Fixed CSS in {path}")

fix_html('index.html')
fix_html('navigate-emails-151260.framer.app/index.html')


# 2. Update assets/earth/holographic-earth.js
earth_path = 'assets/earth/holographic-earth.js'
with open(earth_path, 'r', encoding='utf-8') as f:
    code = f.read()

# In holographic-earth.js:
# Replace:
# hudLabelBox.style.left = boxLeft.toFixed(1) + "px";
# hudLabelBox.style.top = boxTop.toFixed(1) + "px";
# With setProperty with 'important':

old_js_pos = """        hudLabelBox.style.left = boxLeft.toFixed(1) + "px";
        hudLabelBox.style.top = boxTop.toFixed(1) + "px";
        hudLabelBox.style.opacity = boxProgress.toFixed(2);
        hudLabelBox.style.transform = "scale(" + boxScale.toFixed(3) + ")";"""

new_js_pos = """        hudLabelBox.style.setProperty("left", boxLeft.toFixed(1) + "px", "important");
        hudLabelBox.style.setProperty("top", boxTop.toFixed(1) + "px", "important");
        hudLabelBox.style.setProperty("opacity", boxProgress.toFixed(2), "important");
        hudLabelBox.style.setProperty("transform", "scale(" + boxScale.toFixed(3) + ")", "important");"""

assert old_js_pos in code, "old_js_pos not found in holographic-earth.js"
code = code.replace(old_js_pos, new_js_pos)

with open(earth_path, 'w', encoding='utf-8') as f:
    f.write(code)
print("Fixed holographic-earth.js")
