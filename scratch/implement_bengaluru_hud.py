import re

# 1. Update assets/earth/holographic-earth.js
earth_path = 'assets/earth/holographic-earth.js'
with open(earth_path, 'r', encoding='utf-8') as f:
    code = f.read()

# We need to insert the HUD overlay creation right after container & scene setup,
# before render loop, and the HUD update logic inside the render loop,
# plus cleanup in destroy().

# Let's inspect where beaconGroup and blrPulse are set up
beacon_needle = 'beaconGroup.add(blrPulse);'
assert beacon_needle in code, "beacon_needle not found"

hud_setup = '''
    beaconGroup.add(blrPulse);

    // -------------------------------------------------------------
    // Animated Technical HUD Callout Pin for Bengaluru
    // -------------------------------------------------------------
    var hudOverlay = container.querySelector(".earth-hud-callout");
    if (hudOverlay && hudOverlay.parentNode) {
      hudOverlay.parentNode.removeChild(hudOverlay);
    }
    hudOverlay = document.createElement("div");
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
    };
'''

code = code.replace(beacon_needle, hud_setup, 1)

# Now in render() loop:
# Look for: blrPulseMat.opacity = Math.max(0, 0.85 * (1.0 - pulseProgress));
pulse_needle = 'blrPulseMat.opacity = Math.max(0, 0.85 * (1.0 - pulseProgress));'
assert pulse_needle in code, "pulse_needle not found"

hud_render_logic = '''blrPulseMat.opacity = Math.max(0, 0.85 * (1.0 - pulseProgress));

      // -----------------------------------------------------------
      // Track 3D position & camera-facing normal for HUD Callout Pin
      // -----------------------------------------------------------
      var blrWorldPos = new THREE.Vector3();
      blrCore.getWorldPosition(blrWorldPos);

      // Normal vector pointing outwards from Earth center (0,0,0)
      var blrNormal = blrWorldPos.clone().normalize();
      // Vector from Bengaluru to Camera
      var toCamera = camera.position.clone().sub(blrWorldPos).normalize();
      var dotProduct = blrNormal.dot(toCamera);

      var isFacingFront = dotProduct > 0.35;
      var nowTime = performance.now();

      if (isFacingFront) {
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

        hudLabelBox.style.left = boxLeft.toFixed(1) + "px";
        hudLabelBox.style.top = boxTop.toFixed(1) + "px";
        hudLabelBox.style.opacity = boxProgress.toFixed(2);
        hudLabelBox.style.transform = "scale(" + boxScale.toFixed(3) + ")";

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
      }'''

code = code.replace(pulse_needle, hud_render_logic, 1)

# In destroy(): remove hudOverlay if present
destroy_needle = 'if (canvas.parentNode) canvas.parentNode.removeChild(canvas);'
assert destroy_needle in code, "destroy_needle not found"

destroy_addon = '''if (hudOverlay && hudOverlay.parentNode) {
        hudOverlay.parentNode.removeChild(hudOverlay);
      }
      if (canvas.parentNode) canvas.parentNode.removeChild(canvas);'''

code = code.replace(destroy_needle, destroy_addon, 1)

with open(earth_path, 'w', encoding='utf-8') as f:
    f.write(code)
print("Updated assets/earth/holographic-earth.js successfully!")


# 2. Add HUD CSS to index.html and navigate-emails-151260.framer.app/index.html
HUD_CSS = '''
/* ============================================================
   Entrance 3D Globe: Animated Technical HUD Callout Pin
   ============================================================ */
.earth-hud-callout {
  position: absolute !important;
  top: 0 !important;
  left: 0 !important;
  width: 100% !important;
  height: 100% !important;
  pointer-events: none !important;
  overflow: visible !important;
  z-index: 20 !important;
  opacity: 0 !important;
  transition: opacity 0.35s cubic-bezier(0.16, 1, 0.3, 1) !important;
  will-change: opacity, transform !important;
}

.earth-hud-callout.hud-visible {
  opacity: 1 !important;
}

.hud-svg {
  position: absolute !important;
  top: 0 !important;
  left: 0 !important;
  width: 100% !important;
  height: 100% !important;
  overflow: visible !important;
  pointer-events: none !important;
}

.hud-reticle {
  fill: rgba(10, 12, 10, 0.5) !important;
  stroke: #9eff00 !important;
  stroke-width: 1.2px !important;
  filter: drop-shadow(0 0 5px rgba(158, 255, 0, 0.75)) !important;
  will-change: transform, opacity !important;
}

.hud-leader-line {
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
  top: 0 !important;
  left: 0 !important;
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
}

.hud-label-text {
  font-family: "JetBrains Mono", monospace !important;
  font-size: 11px !important;
  font-weight: 700 !important;
  letter-spacing: 0.14em !important;
  text-transform: uppercase !important;
  color: #FFFFFF !important;
  line-height: 1.2em !important;
  text-shadow: 0 0 8px rgba(158, 255, 0, 0.35) !important;
}

.hud-cursor {
  display: inline-block !important;
  width: 6px !important;
  height: 11px !important;
  background-color: #9eff00 !important;
  margin-left: 3px !important;
  vertical-align: middle !important;
  box-shadow: 0 0 6px #9eff00 !important;
  animation: hudCursorBlink 0.75s step-end infinite !important;
}

@keyframes hudCursorBlink {
  0%, 100% { opacity: 1; }
  50% { opacity: 0; }
}

@media (max-width: 860px) {
  .hud-label-box {
    padding: 3px 8px !important;
  }
  .hud-label-text {
    font-size: 9.5px !important;
    letter-spacing: 0.1em !important;
  }
  .hud-cursor {
    width: 5px !important;
    height: 10px !important;
  }
}
'''

def update_html(path):
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    style_idx = html.find('id="tech-archive-enhancements"')
    if style_idx != -1:
        end_style_idx = html.find('</style>', style_idx)
        html = html[:end_style_idx] + HUD_CSS + '\n' + html[end_style_idx:]
        print(f"Added HUD_CSS to {path}")
    else:
        print(f"Warning: tech-archive-enhancements style tag not found in {path}")

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Updated {path} successfully!")

update_html('index.html')
update_html('navigate-emails-151260.framer.app/index.html')
