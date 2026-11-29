import re

# 1. Update assets/earth/holographic-earth.js
earth_path = 'assets/earth/holographic-earth.js'
with open(earth_path, 'r', encoding='utf-8') as f:
    js_content = f.read()

# Replace the HUD creation block
old_creation = """    hudOverlay = document.createElement("div");
    hudOverlay.className = "earth-hud-callout";
    hudOverlay.innerHTML = [
      '<svg class="hud-svg" xmlns="http://www.w3.org/2000/svg">',
      '  <rect class="hud-reticle" x="0" y="0" width="12" height="12" />',
      '  <path class="hud-leader-line" d="M0,0 L0,0 L0,0" />',
      '</svg>',
      '<div class="hud-label-box">',
      '  <span class="hud-label-text"></span><span class="hud-cursor"></span>',
      '</div>'
    ].join("");
    container.appendChild(hudOverlay);

    var hudSvg = hudOverlay.querySelector(".hud-svg");
    var hudReticle = hudOverlay.querySelector(".hud-reticle");
    var hudLeaderLine = hudOverlay.querySelector(".hud-leader-line");
    var hudLabelBox = hudOverlay.querySelector(".hud-label-box");
    var hudLabelText = hudOverlay.querySelector(".hud-label-text");

    var TARGET_HUD_TEXT = "BASED IN BENGALURU";
    var hudState = {
      isFrontFacing: false,
      enterTime: 0,
      typedLength: 0
    };"""

new_creation = """    hudOverlay = document.createElement("div");
    hudOverlay.className = "earth-hud-callout";
    hudOverlay.innerHTML = [
      '<svg class="hud-svg" xmlns="http://www.w3.org/2000/svg">',
      '  <circle class="hud-pin-pulse" cx="0" cy="0" r="0" />',
      '  <rect class="hud-reticle" x="0" y="0" width="12" height="12" />',
      '  <path class="hud-leader-line" d="M0,0 L0,0 L0,0" />',
      '</svg>',
      '<div class="hud-label-box">',
      '  <span class="hud-label-text"></span><span class="hud-cursor"></span>',
      '</div>'
    ].join("");
    container.appendChild(hudOverlay);

    var hudSvg = hudOverlay.querySelector(".hud-svg");
    var hudPinPulse = hudOverlay.querySelector(".hud-pin-pulse");
    var hudReticle = hudOverlay.querySelector(".hud-reticle");
    var hudLeaderLine = hudOverlay.querySelector(".hud-leader-line");
    var hudLabelBox = hudOverlay.querySelector(".hud-label-box");
    var hudLabelText = hudOverlay.querySelector(".hud-label-text");
    var hudCursor = hudOverlay.querySelector(".hud-cursor");

    var TARGET_HUD_TEXT = "BASED IN BENGALURU";
    var hudState = {
      isFrontFacing: false,
      enterTime: 0
    };"""

assert old_creation in js_content, "old_creation not found in holographic-earth.js"
js_content = js_content.replace(old_creation, new_creation)

# Replace the animation update block inside render()
old_render_block = """      if (isFacingFront) {
        if (!hudState.isFrontFacing) {
          hudState.isFrontFacing = true;
          hudState.enterTime = nowTime;
          hudState.typedLength = 0;
          hudLabelText.textContent = "";
          hudOverlay.classList.add("hud-visible");
        }

        // Project 3D coordinate to 2D screen space inside container
        var screenPos = blrWorldPos.clone().project(camera);
        var cw = container.clientWidth || 440;
        var ch = container.clientHeight || 420;
        var bx = (screenPos.x * 0.5 + 0.5) * cw;
        var by = (-screenPos.y * 0.5 + 0.5) * ch;

        var elapsedSinceEnter = nowTime - hudState.enterTime;

        // Stage 1: Reticle locks onto Bengaluru dot (0ms - 220ms)
        var reticleProgress = Math.min(1.0, elapsedSinceEnter / 220);
        var reticleScale = 1.6 - 0.6 * reticleProgress;
        var baseReticleSize = cw < 400 ? 10 : 12;
        var curReticleSize = baseReticleSize * reticleScale;
        hudReticle.setAttribute("x", (bx - curReticleSize / 2).toFixed(1));
        hudReticle.setAttribute("y", (by - curReticleSize / 2).toFixed(1));
        hudReticle.setAttribute("width", curReticleSize.toFixed(1));
        hudReticle.setAttribute("height", curReticleSize.toFixed(1));
        hudReticle.style.opacity = Math.min(1.0, reticleProgress * 1.5).toFixed(2);

        // Stage 2: Leader line draws outward (140ms - 420ms)
        var lineStartT = 140;
        var lineDur = 260;
        var lineProgress = Math.max(0.0, Math.min(1.0, (elapsedSinceEnter - lineStartT) / lineDur));

        var halfS = baseReticleSize / 2;
        var diagLen = Math.min(cw < 400 ? 30 : 46, Math.max(22, cw * 0.08));
        var elbowLen = Math.min(cw < 400 ? 16 : 24, Math.max(12, cw * 0.04));

        // Edge detection to prevent clipping on mobile / narrow viewports
        var estimatedBoxWidth = cw < 400 ? 122 : 144;
        var goLeft = false;
        var containerRect = container.getBoundingClientRect();
        if (containerRect.left + bx + halfS + diagLen + elbowLen + estimatedBoxWidth > window.innerWidth - 12) {
          goLeft = true;
        }

        var dirSign = goLeft ? -1 : 1;
        var startX = bx + dirSign * halfS;
        var startY = by - halfS;
        var elbowX = startX + dirSign * diagLen;
        var elbowY = startY - diagLen;
        var endX = elbowX + dirSign * elbowLen;
        var endY = elbowY;

        var pathD = "M " + startX.toFixed(1) + " " + startY.toFixed(1) +
                    " L " + elbowX.toFixed(1) + " " + elbowY.toFixed(1) +
                    " L " + endX.toFixed(1) + " " + endY.toFixed(1);
        hudLeaderLine.setAttribute("d", pathD);

        var totalPathLen = Math.sqrt(2 * diagLen * diagLen) + elbowLen;
        hudLeaderLine.style.strokeDasharray = totalPathLen.toFixed(1);
        hudLeaderLine.style.strokeDashoffset = (totalPathLen * (1.0 - lineProgress)).toFixed(1);
        hudLeaderLine.style.opacity = lineProgress > 0 ? "1" : "0";

        // Stage 3: Label box fades & expands in (300ms - 500ms)
        var boxStartT = 300;
        var boxDur = 200;
        var boxProgress = Math.max(0.0, Math.min(1.0, (elapsedSinceEnter - boxStartT) / boxDur));
        var boxScale = 0.85 + 0.15 * boxProgress;

        var actualBoxWidth = hudLabelBox.offsetWidth || estimatedBoxWidth;
        var actualBoxHeight = hudLabelBox.offsetHeight || 24;

        var boxLeft = goLeft ? (endX - actualBoxWidth) : endX;
        var boxTop = endY - actualBoxHeight / 2;

        hudLabelBox.style.setProperty("left", boxLeft.toFixed(1) + "px", "important");
        hudLabelBox.style.setProperty("top", boxTop.toFixed(1) + "px", "important");
        hudLabelBox.style.setProperty("opacity", boxProgress.toFixed(2), "important");
        hudLabelBox.style.setProperty("transform", "scale(" + boxScale.toFixed(3) + ")", "important");

        // Stage 4: Typewriter text animation (starts around 420ms)
        var typeStartT = 420;
        if (elapsedSinceEnter >= typeStartT) {
          var charInterval = 34; // ms per character
          var targetChars = Math.min(
            TARGET_HUD_TEXT.length,
            Math.floor((elapsedSinceEnter - typeStartT) / charInterval)
          );
          if (targetChars !== hudState.typedLength) {
            hudState.typedLength = targetChars;
            hudLabelText.textContent = TARGET_HUD_TEXT.substring(0, targetChars);
          }
        }
      } else {
        if (hudState.isFrontFacing) {
          hudState.isFrontFacing = false;
          hudOverlay.classList.remove("hud-visible");
        }
      }"""

new_render_block = """      if (isFacingFront) {
        if (!hudState.isFrontFacing) {
          hudState.isFrontFacing = true;
          hudState.enterTime = nowTime;
          hudLabelText.textContent = "";
          hudOverlay.classList.add("hud-visible");
        }

        // Project 3D coordinate to 2D screen space inside container
        var screenPos = blrWorldPos.clone().project(camera);
        var cw = container.clientWidth || 440;
        var ch = container.clientHeight || 420;
        var bx = (screenPos.x * 0.5 + 0.5) * cw;
        var by = (-screenPos.y * 0.5 + 0.5) * ch;

        var elapsedSinceEnter = nowTime - hudState.enterTime;

        // -----------------------------------------------------------
        // Stage 1: The Pin Drop onto Bengaluru (200ms - 650ms)
        // -----------------------------------------------------------
        var PIN_DROP_START = 200;
        var PIN_DROP_DUR = 450;
        var dropProgress = Math.max(0.0, Math.min(1.0, (elapsedSinceEnter - PIN_DROP_START) / PIN_DROP_DUR));
        var easeDrop = 1.0 - Math.pow(1.0 - dropProgress, 3); // Ease out cubic
        var reticleScale = 1.0 + (1.0 - easeDrop) * 1.4; // Drops/scales from 2.4 down to 1.0
        var dropOffsetY = (1.0 - easeDrop) * 20; // Drops 20px down onto Bengaluru coordinate

        var baseReticleSize = cw < 400 ? 10 : 12;
        var curReticleSize = baseReticleSize * reticleScale;
        var curReticleY = by - dropOffsetY;

        hudReticle.setAttribute("x", (bx - curReticleSize / 2).toFixed(1));
        hudReticle.setAttribute("y", (curReticleY - curReticleSize / 2).toFixed(1));
        hudReticle.setAttribute("width", curReticleSize.toFixed(1));
        hudReticle.setAttribute("height", curReticleSize.toFixed(1));
        hudReticle.style.opacity = Math.min(1.0, dropProgress * 2.5).toFixed(2);

        // Radar pulse ring on pin impact (600ms - 1000ms)
        var pulseProgress = Math.max(0.0, Math.min(1.0, (elapsedSinceEnter - 600) / 400));
        var pulseR = 4.0 + pulseProgress * 20.0;
        var pulseOp = Math.max(0.0, (1.0 - pulseProgress) * 0.85);

        // -----------------------------------------------------------
        // Stage 2: Leader line draws outward (550ms - 900ms)
        // -----------------------------------------------------------
        var LINE_START = 550;
        var LINE_DUR = 350;
        var lineProgress = Math.max(0.0, Math.min(1.0, (elapsedSinceEnter - LINE_START) / LINE_DUR));

        var halfS = baseReticleSize / 2;
        var diagLen = Math.min(cw < 400 ? 30 : 46, Math.max(22, cw * 0.08));
        var elbowLen = Math.min(cw < 400 ? 16 : 24, Math.max(12, cw * 0.04));

        // Edge detection to prevent clipping on mobile / narrow viewports
        var estimatedBoxWidth = cw < 400 ? 122 : 144;
        var goLeft = false;
        var containerRect = container.getBoundingClientRect();
        if (containerRect.left + bx + halfS + diagLen + elbowLen + estimatedBoxWidth > window.innerWidth - 12) {
          goLeft = true;
        }

        var dirSign = goLeft ? -1 : 1;
        var startX = bx + dirSign * halfS;
        var startY = by - halfS;
        var elbowX = startX + dirSign * diagLen;
        var elbowY = startY - diagLen;
        var endX = elbowX + dirSign * elbowLen;
        var endY = elbowY;

        var pathD = "M " + startX.toFixed(1) + " " + startY.toFixed(1) +
                    " L " + elbowX.toFixed(1) + " " + elbowY.toFixed(1) +
                    " L " + endX.toFixed(1) + " " + endY.toFixed(1);
        hudLeaderLine.setAttribute("d", pathD);

        var totalPathLen = Math.sqrt(2 * diagLen * diagLen) + elbowLen;
        hudLeaderLine.style.strokeDasharray = totalPathLen.toFixed(1);
        hudLeaderLine.style.strokeDashoffset = (totalPathLen * (1.0 - lineProgress)).toFixed(1);
        hudLeaderLine.style.opacity = lineProgress > 0 ? "1" : "0";

        // -----------------------------------------------------------
        // Stage 3: Label box fades & expands in (850ms - 1100ms)
        // -----------------------------------------------------------
        var BOX_START = 850;
        var BOX_DUR = 250;
        var boxProgress = Math.max(0.0, Math.min(1.0, (elapsedSinceEnter - BOX_START) / BOX_DUR));
        var boxScale = 0.85 + 0.15 * boxProgress;

        var actualBoxWidth = hudLabelBox.offsetWidth || estimatedBoxWidth;
        var actualBoxHeight = hudLabelBox.offsetHeight || 24;

        var boxLeft = goLeft ? (endX - actualBoxWidth) : endX;
        var boxTop = endY - actualBoxHeight / 2;

        hudLabelBox.style.setProperty("left", boxLeft.toFixed(1) + "px", "important");
        hudLabelBox.style.setProperty("top", boxTop.toFixed(1) + "px", "important");
        hudLabelBox.style.setProperty("opacity", boxProgress.toFixed(2), "important");
        hudLabelBox.style.setProperty("transform", "scale(" + boxScale.toFixed(3) + ")", "important");

        // -----------------------------------------------------------
        // Stage 4: Typewriter Animation & Looping Cadence (starts at 1100ms)
        // -----------------------------------------------------------
        var TYPE_INTERVAL = 70; // ms per char (deliberate, human-readable typewriter cadence)
        var FULL_LEN = TARGET_HUD_TEXT.length; // 18 chars
        var TYPE_DUR = FULL_LEN * TYPE_INTERVAL; // 18 * 70 = 1260ms
        var HOLD_DUR = 3600; // 3.6s hold to read "BASED IN BENGALURU"
        var ERASE_INTERVAL = 35; // 35ms per char erase
        var ERASE_DUR = FULL_LEN * ERASE_INTERVAL; // 18 * 35 = 630ms
        var PAUSE_DUR = 500; // 500ms pause with cursor blinking before next cycle
        var TOTAL_CYCLE = TYPE_DUR + HOLD_DUR + ERASE_DUR + PAUSE_DUR; // 5990ms (~6.0s)

        if (elapsedSinceEnter < 1100) {
          hudLabelText.textContent = "";
          hudCursor.style.animation = "hudCursorBlink 0.75s step-end infinite";
        } else {
          var cycleElapsed = elapsedSinceEnter - 1100;
          var subT = cycleElapsed % TOTAL_CYCLE;

          if (subT < TYPE_DUR) {
            // Typing state!
            var charCount = Math.min(FULL_LEN, Math.floor(subT / TYPE_INTERVAL) + 1);
            hudLabelText.textContent = TARGET_HUD_TEXT.substring(0, charCount);
            hudCursor.style.animation = "none";
            hudCursor.style.opacity = "1";

            // If start of new loop, trigger a subtle pin pulse
            if (cycleElapsed >= TOTAL_CYCLE && subT < 400) {
              var loopPing = subT / 400;
              pulseR = 4.0 + loopPing * 16.0;
              pulseOp = Math.max(0.0, (1.0 - loopPing) * 0.75);
            }
          } else if (subT < TYPE_DUR + HOLD_DUR) {
            // Hold full text state!
            hudLabelText.textContent = TARGET_HUD_TEXT;
            hudCursor.style.animation = "hudCursorBlink 0.75s step-end infinite";
          } else if (subT < TYPE_DUR + HOLD_DUR + ERASE_DUR) {
            // Backspacing / erasing state!
            var eraseElapsed = subT - (TYPE_DUR + HOLD_DUR);
            var remainingChars = Math.max(0, FULL_LEN - Math.floor(eraseElapsed / ERASE_INTERVAL) - 1);
            hudLabelText.textContent = TARGET_HUD_TEXT.substring(0, remainingChars);
            hudCursor.style.animation = "none";
            hudCursor.style.opacity = "1";
          } else {
            // Short pause before next typing loop!
            hudLabelText.textContent = "";
            hudCursor.style.animation = "hudCursorBlink 0.75s step-end infinite";
          }
        }

        // Apply radar pulse ring coords & opacity
        hudPinPulse.setAttribute("cx", bx.toFixed(1));
        hudPinPulse.setAttribute("cy", by.toFixed(1));
        hudPinPulse.setAttribute("r", pulseR.toFixed(1));
        hudPinPulse.style.opacity = pulseOp.toFixed(2);

      } else {
        if (hudState.isFrontFacing) {
          hudState.isFrontFacing = false;
          hudOverlay.classList.remove("hud-visible");
        }
      }"""

assert old_render_block in js_content, "old_render_block not found in holographic-earth.js"
js_content = js_content.replace(old_render_block, new_render_block)

with open(earth_path, 'w', encoding='utf-8') as f:
    f.write(js_content)
print("Updated assets/earth/holographic-earth.js successfully!")

# 2. Update CSS in index.html and navigate-emails-151260.framer.app/index.html
html_paths = ['index.html', 'navigate-emails-151260.framer.app/index.html']
for p in html_paths:
    with open(p, 'r', encoding='utf-8') as f:
        html = f.read()

    # Add .hud-pin-pulse and ensure min-height on .hud-label-box
    old_css_part = """.hud-leader-line {
  fill: none !important;
  stroke: #9eff00 !important;
  stroke-width: 1.25px !important;
  stroke-linecap: round !important;
  stroke-linejoin: round !important;
  filter: drop-shadow(0 0 4px rgba(158, 255, 0, 0.6)) !important;
  will-change: stroke-dashoffset, opacity !important;
}

.hud-label-box {
  position: absolute !important;
  /* Removed static top/left !important so JS can dynamically position at end of leader line */
  display: inline-flex !important;
  align-items: center !important;
  background: rgba(10, 12, 10, 0.92) !important;
  border: 1px solid #9eff00 !important;
  box-shadow: 0 0 12px rgba(158, 255, 0, 0.32), inset 0 0 8px rgba(158, 255, 0, 0.08) !important;
  padding: 4px 10px !important;
  border-radius: 1px !important;
  pointer-events: none !important;
  white-space: nowrap !important;
  backdrop-filter: blur(6px) !important;
  -webkit-backdrop-filter: blur(6px) !important;
  will-change: transform, opacity !important;
  transform-origin: left center !important;
}"""

    new_css_part = """.hud-leader-line {
  fill: none !important;
  stroke: #9eff00 !important;
  stroke-width: 1.25px !important;
  stroke-linecap: round !important;
  stroke-linejoin: round !important;
  filter: drop-shadow(0 0 4px rgba(158, 255, 0, 0.6)) !important;
  will-change: stroke-dashoffset, opacity !important;
}

.hud-pin-pulse {
  fill: none !important;
  stroke: #9eff00 !important;
  stroke-width: 1.2px !important;
  pointer-events: none !important;
  filter: drop-shadow(0 0 4px rgba(158, 255, 0, 0.75)) !important;
  opacity: 0 !important;
}

.hud-label-box {
  position: absolute !important;
  /* Removed static top/left !important so JS can dynamically position at end of leader line */
  display: inline-flex !important;
  align-items: center !important;
  background: rgba(10, 12, 10, 0.92) !important;
  border: 1px solid #9eff00 !important;
  box-shadow: 0 0 12px rgba(158, 255, 0, 0.32), inset 0 0 8px rgba(158, 255, 0, 0.08) !important;
  padding: 4px 10px !important;
  border-radius: 1px !important;
  pointer-events: none !important;
  white-space: nowrap !important;
  backdrop-filter: blur(6px) !important;
  -webkit-backdrop-filter: blur(6px) !important;
  will-change: transform, opacity !important;
  transform-origin: left center !important;
  min-height: 24px !important;
  box-sizing: border-box !important;
}"""

    assert old_css_part in html, f"old_css_part not found in {p}"
    html = html.replace(old_css_part, new_css_part)

    with open(p, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Updated CSS in {p} successfully!")

