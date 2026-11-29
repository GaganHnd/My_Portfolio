# Script to update index.html and navigate-emails-151260.framer.app/index.html

head_script = '''<script>
  // Ensure every page load and refresh starts at the very top (Hero section)
  if ('scrollRestoration' in history) {
    history.scrollRestoration = 'manual';
  }
  if (window.location.hash) {
    try {
      history.replaceState(null, '', window.location.pathname + window.location.search);
    } catch (e) {}
  }
  window.scrollTo(0, 0);
  window.addEventListener('beforeunload', function() {
    window.scrollTo(0, 0);
  });
</script>'''

def update_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Add head_script right after <head> or after charset
    if '<script id="page-top-reset-script">' not in html:
        head_tag = '<head>'
        assert head_tag in html, f"<head> not found in {path}"
        html = html.replace(head_tag, f'{head_tag}\n{head_script}', 1)

    # 2. Update fixed-nav-anchor-script
    old_script_start = '<script id="fixed-nav-anchor-script">'
    old_script_end = '</script>\n<script id="realistic-earth-engine"'

    s_idx = html.find(old_script_start)
    e_idx = html.find(old_script_end)
    assert s_idx != -1 and e_idx != -1, f"fixed-nav-anchor-script not found in {path}"

    new_fixed_script = '''<script id="fixed-nav-anchor-script">
(function initFixedNavAnchors() {
  // Ensure scroll is at top on load
  if ('scrollRestoration' in history) {
    history.scrollRestoration = 'manual';
  }
  window.scrollTo(0, 0);

  if (window.location.hash && history.replaceState) {
    try {
      history.replaceState(null, '', window.location.pathname + window.location.search);
    } catch(e) {}
  }

  window.addEventListener('DOMContentLoaded', function() {
    window.scrollTo(0, 0);
  });

  window.addEventListener('load', function() {
    window.scrollTo(0, 0);
    setTimeout(function() {
      window.scrollTo(0, 0);
    }, 60);
  });

  function getNavbarHeight() {
    var nav = document.querySelector('.framer-aeblg1');
    return nav ? nav.getBoundingClientRect().height : 60;
  }

  function scrollToTarget(targetId, smooth) {
    var targetEl = document.getElementById(targetId) || document.querySelector('[data-framer-name*="' + targetId + '"]');
    if (!targetEl) return false;

    var navHeight = getNavbarHeight();
    var offset = navHeight + 20; // 20px clean negative space between navbar border and section heading
    var targetY = window.pageYOffset + targetEl.getBoundingClientRect().top - offset;

    window.scrollTo({
      top: Math.max(0, targetY),
      behavior: smooth ? 'smooth' : 'auto'
    });

    return true;
  }

  function handleAnchorClick(e) {
    var anchor = e.target.closest('a');
    if (!anchor) return;
    var href = anchor.getAttribute('href');
    if (!href) return;
    var hashIndex = href.indexOf('#');
    if (hashIndex === -1) return;
    var targetId = href.substring(hashIndex + 1);
    if (!targetId) return;

    var targetEl = document.getElementById(targetId);
    if (!targetEl) return;

    // Prevent default or synthetic router hijacking
    e.preventDefault();
    e.stopImmediatePropagation();

    scrollToTarget(targetId, true);
  }

  // Window capturing listener ensures execution before any framework router handlers
  window.addEventListener('click', handleAnchorClick, true);
})();'''

    html = html[:s_idx] + new_fixed_script + html[e_idx:]

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Updated {path} successfully!")

update_file('index.html')
update_file('navigate-emails-151260.framer.app/index.html')
