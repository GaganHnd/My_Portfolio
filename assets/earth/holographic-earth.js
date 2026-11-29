(function () {
  function isWebGLAvailable() {
    try {
      var canvas = document.createElement("canvas");
      return !!(
        window.WebGLRenderingContext &&
        (canvas.getContext("webgl") || canvas.getContext("experimental-webgl"))
      );
    } catch (e) {
      return false;
    }
  }

  var activeEarthInstance = null;

  window.__initRealisticEarth = function (container) {
    if (!container) return;

    if (typeof THREE === "undefined") {
      var fallback = container.querySelector(".earth-fallback");
      if (fallback) fallback.style.display = "block";
      return;
    }

    if (!isWebGLAvailable()) {
      var fallback = container.querySelector(".earth-fallback");
      if (fallback) fallback.style.display = "block";
      return;
    }

    if (
      activeEarthInstance &&
      activeEarthInstance.container === container &&
      container.contains(activeEarthInstance.canvas)
    ) {
      return activeEarthInstance.destroy;
    }

    if (activeEarthInstance) {
      activeEarthInstance.destroy();
      activeEarthInstance = null;
    }

    var svgs = container.querySelectorAll("svg");
    svgs.forEach(function (s) {
      s.remove();
    });

    var w = container.clientWidth || 440;
    var h = container.clientHeight || 420;

    var scene = new THREE.Scene();
    // Camera distance 5.707 reduces globe size by 8% from 5.25 (5.25 / 0.92 = 5.707)
    var camera = new THREE.PerspectiveCamera(40, w / h, 0.1, 100);
    camera.position.set(0, 0, 5.707);

    var renderer;
    try {
      renderer = new THREE.WebGLRenderer({
        antialias: true,
        alpha: true,
        powerPreference: "high-performance",
      });
    } catch (err) {
      console.warn("WebGL init failed:", err);
      var fallback = container.querySelector(".earth-fallback");
      if (fallback) fallback.style.display = "block";
      return;
    }

    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(w, h, false);
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.05;

    var canvas = renderer.domElement;
    canvas.id = "realistic-earth-canvas";
    canvas.style.width = "100%";
    canvas.style.height = "100%";
    canvas.style.display = "block";
    canvas.style.cursor = "grab";
    canvas.style.position = "absolute";
    canvas.style.top = "0";
    canvas.style.left = "0";
    canvas.style.pointerEvents = "auto";
    canvas.style.userSelect = "none";
    canvas.style.touchAction = "none";

    container.appendChild(canvas);

    // Coordinate conversion helper
    var R_BASE = 1.80;
    function toXYZ(lon, lat, r) {
      var radius = r || R_BASE;
      var phi = (90 - lat) * (Math.PI / 180);
      var theta = (lon + 180) * (Math.PI / 180);
      return [
        -radius * Math.sin(phi) * Math.cos(theta),
        radius * Math.cos(phi),
        radius * Math.sin(phi) * Math.sin(theta),
      ];
    }

    // Glow sprite generator for the Bengaluru beacon
    function createGlowTexture() {
      var cv = document.createElement("canvas");
      cv.width = 64;
      cv.height = 64;
      var ctx = cv.getContext("2d");
      var grad = ctx.createRadialGradient(32, 32, 0, 32, 32, 32);
      grad.addColorStop(0, "#FFFFFF");
      grad.addColorStop(0.25, "#B7FF00");
      grad.addColorStop(0.65, "rgba(183, 255, 0, 0.45)");
      grad.addColorStop(1, "rgba(183, 255, 0, 0)");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(32, 32, 32, 0, Math.PI * 2);
      ctx.fill();
      return new THREE.CanvasTexture(cv);
    }
    var glowTex = createGlowTexture();

    // Textures
    var texLoader = new THREE.TextureLoader();
    var diffuseMap = texLoader.load("/assets/earth/earth_holo_geo_2048.png");
    var normalMap = texLoader.load("/assets/earth/earth_normal_2048.jpg");

    // Axial tilt group (23.4 degrees)
    var worldTiltGroup = new THREE.Group();
    worldTiltGroup.rotation.z = -0.38;
    scene.add(worldTiltGroup);

    var earthGroup = new THREE.Group();
    worldTiltGroup.add(earthGroup);

    // 1. Base Earth Sphere (Dark holographic cartography with digital micro-mesh)
    var sphereGeo = new THREE.SphereGeometry(R_BASE, 64, 64);
    var earthMat = new THREE.MeshPhongMaterial({
      map: diffuseMap,
      normalMap: normalMap,
      normalScale: new THREE.Vector2(0.40, 0.40),
      specular: new THREE.Color(0x0e1111),
      shininess: 8,
    });
    var earthMesh = new THREE.Mesh(sphereGeo, earthMat);
    earthMesh.rotation.y = 2.55; // Asia and India front-facing
    earthGroup.add(earthMesh);

    // 2. Holographic Geodesic Cage (translucent dark graphite wireframe)
    var cageGeo = new THREE.IcosahedronGeometry(R_BASE + 0.002, 3);
    var cageMat = new THREE.MeshBasicMaterial({
      color: 0x3a4848,
      wireframe: true,
      transparent: true,
      opacity: 0.14,
      depthWrite: false,
    });
    var cageMesh = new THREE.Mesh(cageGeo, cageMat);
    cageMesh.rotation.y = 2.55;
    earthGroup.add(cageMesh);

    // 3. 3D Luminous White Country Boundaries (Vector Lines)
    var borderGroup = new THREE.Group();
    borderGroup.rotation.y = 2.55;
    earthGroup.add(borderGroup);

    fetch("/assets/earth/ne_110m_admin_0_countries.json")
      .then(function (res) {
        return res.json();
      })
      .then(function (data) {
        var points = [];
        var R_LINE = R_BASE + 0.003;
        function processRing(coords) {
          for (var i = 0; i < coords.length - 1; i++) {
            var c1 = coords[i];
            var c2 = coords[i + 1];
            if (Math.abs(c1[0] - c2[0]) > 180) continue;
            var p1 = toXYZ(c1[0], c1[1], R_LINE);
            var p2 = toXYZ(c2[0], c2[1], R_LINE);
            points.push(p1[0], p1[1], p1[2]);
            points.push(p2[0], p2[1], p2[2]);
          }
        }
        data.features.forEach(function (f) {
          var geom = f.geometry;
          if (geom.type === "Polygon") {
            geom.coordinates.forEach(processRing);
          } else if (geom.type === "MultiPolygon") {
            geom.coordinates.forEach(function (poly) {
              poly.forEach(processRing);
            });
          }
        });

        var borderGeo = new THREE.BufferGeometry();
        borderGeo.setAttribute(
          "position",
          new THREE.Float32BufferAttribute(points, 3)
        );
        var borderMat = new THREE.LineBasicMaterial({
          color: 0xffffff,
          transparent: true,
          opacity: 0.50,
          depthWrite: false,
        });
        var borderLines = new THREE.LineSegments(borderGeo, borderMat);
        borderGroup.add(borderLines);
      })
      .catch(function (err) {
        console.warn("Failed loading vector borders:", err);
      });

    // 4. Dedicated Bengaluru Beacon on India (clean, purposeful telemetry)
    var beaconGroup = new THREE.Group();
    beaconGroup.rotation.y = 2.55;
    earthGroup.add(beaconGroup);

    var blrPos = toXYZ(77.5946, 12.9716, R_BASE + 0.009);
    var blrDir = new THREE.Vector3(blrPos[0], blrPos[1], blrPos[2]).normalize();

    var blrCoreMat = new THREE.SpriteMaterial({
      map: glowTex,
      color: 0xffffff,
      transparent: true,
      blending: THREE.AdditiveBlending,
    });
    var blrCore = new THREE.Sprite(blrCoreMat);
    blrCore.position.set(blrPos[0], blrPos[1], blrPos[2]);
    blrCore.scale.set(0.08, 0.08, 1);
    beaconGroup.add(blrCore);

    var blrPulseGeo = new THREE.RingGeometry(0.025, 0.045, 32);
    var blrPulseMat = new THREE.MeshBasicMaterial({
      color: 0xb7ff00,
      transparent: true,
      opacity: 0.85,
      side: THREE.DoubleSide,
      depthWrite: false,
    });
    var blrPulse = new THREE.Mesh(blrPulseGeo, blrPulseMat);
    blrPulse.position.set(blrPos[0], blrPos[1], blrPos[2]);
    blrPulse.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), blrDir);
    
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
    };


    // 5. Clean, Delicate Orbital Lines (without random floating dots)
    var orbitalGroup = new THREE.Group();
    scene.add(orbitalGroup);

    // Orbit 1: Tilted electric-lime track (radius 2.04)
    var orbit1Curve = new THREE.EllipseCurve(0, 0, 2.04, 2.04, 0, 2 * Math.PI, false, 0);
    var orbit1Pts = orbit1Curve
      .getPoints(128)
      .map(function (p) {
        return new THREE.Vector3(p.x, p.y, 0);
      });
    var orbit1Geo = new THREE.BufferGeometry().setFromPoints(orbit1Pts);
    var orbit1Mat = new THREE.LineBasicMaterial({
      color: 0xb7ff00,
      transparent: true,
      opacity: 0.22,
      depthWrite: false,
    });
    var orbit1Line = new THREE.LineLoop(orbit1Geo, orbit1Mat);
    orbit1Line.rotation.x = 0.65;
    orbit1Line.rotation.y = 0.35;
    orbitalGroup.add(orbit1Line);

    // Orbit 2: Tilted luminous off-white track (radius 2.14)
    var orbit2Curve = new THREE.EllipseCurve(0, 0, 2.14, 2.14, 0, 2 * Math.PI, false, 0);
    var orbit2Pts = orbit2Curve
      .getPoints(128)
      .map(function (p) {
        return new THREE.Vector3(p.x, p.y, 0);
      });
    var orbit2Geo = new THREE.BufferGeometry().setFromPoints(orbit2Pts);
    var orbit2Mat = new THREE.LineBasicMaterial({
      color: 0xd9deda,
      transparent: true,
      opacity: 0.16,
      depthWrite: false,
    });
    var orbit2Line = new THREE.LineLoop(orbit2Geo, orbit2Mat);
    orbit2Line.rotation.x = -0.55;
    orbit2Line.rotation.z = 0.45;
    orbitalGroup.add(orbit2Line);

    // Two animated electric-lime (#B7FF00) orbital particles
    var particle1Mat = new THREE.SpriteMaterial({
      map: glowTex,
      color: 0xb7ff00,
      transparent: true,
      opacity: 0.95,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
    });
    var particle1 = new THREE.Sprite(particle1Mat);
    particle1.scale.set(0.085, 0.085, 1);
    orbitalGroup.add(particle1);

    var particle2Mat = new THREE.SpriteMaterial({
      map: glowTex,
      color: 0xb7ff00,
      transparent: true,
      opacity: 0.95,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
    });
    var particle2 = new THREE.Sprite(particle2Mat);
    particle2.scale.set(0.075, 0.075, 1);
    orbitalGroup.add(particle2);

    // 6. Restrained Electric-Lime Atmospheric Rim Glow
    var atmosGeo = new THREE.SphereGeometry(R_BASE + 0.0035, 64, 64);
    var atmosMat = new THREE.ShaderMaterial({
      vertexShader: [
        "varying vec3 vNormal;",
        "varying vec3 vPosition;",
        "void main() {",
        "  vNormal = normalize(normalMatrix * normal);",
        "  vPosition = (modelViewMatrix * vec4(position, 1.0)).xyz;",
        "  gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);",
        "}",
      ].join("\n"),
      fragmentShader: [
        "varying vec3 vNormal;",
        "varying vec3 vPosition;",
        "void main() {",
        "  vec3 viewDir = normalize(-vPosition);",
        "  float dotNV = dot(vNormal, viewDir);",
        "  float rim = 1.0 - max(0.0, dotNV);",
        "  rim = pow(rim, 3.2);",
        "  vec3 lightDir = normalize(vec3(-1.0, 0.4, 0.8));",
        "  float lightFactor = max(0.0, dot(vNormal, lightDir));",
        "  float intensity = rim * (0.35 + 0.65 * lightFactor);",
        "  vec3 limeAtmosphere = vec3(0.718, 1.0, 0.0);",
        "  gl_FragColor = vec4(limeAtmosphere, intensity * 0.42);",
        "}",
      ].join("\n"),
      transparent: true,
      blending: THREE.AdditiveBlending,
      side: THREE.BackSide,
      depthWrite: false,
    });
    var atmosMesh = new THREE.Mesh(atmosGeo, atmosMat);
    worldTiltGroup.add(atmosMesh);

    // Lighting setup
    var keyLight = new THREE.DirectionalLight(0xffffff, 1.35);
    keyLight.position.set(-5, 2.5, 4);
    scene.add(keyLight);

    var ambientLight = new THREE.AmbientLight(0x0c0f0f, 1.1);
    scene.add(ambientLight);

    var rimLight = new THREE.DirectionalLight(0xb7ff00, 0.70);
    rimLight.position.set(4, 2, -3);
    scene.add(rimLight);

    var spaceFill = new THREE.DirectionalLight(0x151818, 0.30);
    spaceFill.position.set(4, -2, -2);
    scene.add(spaceFill);

    // Animation & Smooth Interaction Variables
    var BASE_SPIN = 0.00065;
    var HOVER_SPIN = 0.00018;
    var currentSpinSpeed = BASE_SPIN;
    var isHovered = false;
    var isDragging = false;
    var targetTiltX = 0,
      targetTiltY = 0;
    var currentTiltX = 0,
      currentTiltY = 0;
    var currentRotY = 2.55; // India centered
    var dragVelocityX = 0,
      dragVelocityY = 0;
    var lastPointerX = 0,
      lastPointerY = 0;
    var isVisible = true;
    var animFrameId = null;
    var clock = new THREE.Clock();

    function onPointerMove(e) {
      var rect = container.getBoundingClientRect();
      var cx = rect.left + rect.width / 2;
      var cy = rect.top + rect.height / 2;

      var dx = (e.clientX - cx) / (window.innerWidth / 2);
      var dy = (e.clientY - cy) / (window.innerHeight / 2);

      // Subtle, controlled cursor-responsive tilt
      targetTiltX = Math.max(-0.20, Math.min(0.20, dy * 0.28));
      targetTiltY = Math.max(-0.28, Math.min(0.28, dx * 0.35));

      if (isDragging) {
        var deltaX = (e.clientX - lastPointerX) * 0.005;
        var deltaY = (e.clientY - lastPointerY) * 0.005;
        dragVelocityX = deltaX;
        dragVelocityY = deltaY;
        lastPointerX = e.clientX;
        lastPointerY = e.clientY;
      }
    }

    function onPointerEnter() {
      isHovered = true;
    }
    function onPointerLeave() {
      isHovered = false;
      targetTiltX = 0;
      targetTiltY = 0;
    }

    function onPointerDown(e) {
      isDragging = true;
      lastPointerX = e.clientX;
      lastPointerY = e.clientY;
      dragVelocityX = 0;
      dragVelocityY = 0;
      canvas.style.cursor = "grabbing";
      window.addEventListener("pointerup", onPointerUp);
    }

    function onPointerUp() {
      isDragging = false;
      canvas.style.cursor = "grab";
      window.removeEventListener("pointerup", onPointerUp);
    }

    container.addEventListener("pointerenter", onPointerEnter);
    container.addEventListener("pointerleave", onPointerLeave);
    window.addEventListener("pointermove", onPointerMove, { passive: true });
    canvas.addEventListener("pointerdown", onPointerDown);

    function onResize() {
      var width = container.clientWidth || 440;
      var height = container.clientHeight || 420;
      camera.aspect = width / height;
      camera.updateProjectionMatrix();
      renderer.setSize(width, height, false);
    }

    var resizeObserver = null;
    if (window.ResizeObserver) {
      resizeObserver = new ResizeObserver(onResize);
      resizeObserver.observe(container);
    } else {
      window.addEventListener("resize", onResize);
    }

    var intersectionObserver = null;
    if (window.IntersectionObserver) {
      intersectionObserver = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            isVisible = entry.isIntersecting;
            if (isVisible && !animFrameId) {
              animFrameId = requestAnimationFrame(render);
            }
          });
        },
        { threshold: 0.05 }
      );
      intersectionObserver.observe(container);
    }

    // Render loop
    function render() {
      if (!isVisible) {
        animFrameId = null;
        return;
      }

      var elapsedTime = clock.getElapsedTime();

      // Smooth lerp on tilt
      currentTiltX += (targetTiltX - currentTiltX) * 0.045;
      currentTiltY += (targetTiltY - currentTiltY) * 0.045;

      worldTiltGroup.rotation.x = currentTiltX;
      worldTiltGroup.rotation.y = currentTiltY;
      worldTiltGroup.rotation.z = -0.38 + currentTiltY * 0.12;

      // Parallax on orbital rings
      orbitalGroup.rotation.x = currentTiltX * 0.45;
      orbitalGroup.rotation.y = currentTiltY * 0.45;

      // Silky smooth rotation transition between idle and hover
      var targetSpin = isHovered ? HOVER_SPIN : BASE_SPIN;
      currentSpinSpeed += (targetSpin - currentSpinSpeed) * 0.04;

      if (isDragging) {
        currentRotY += dragVelocityX;
      } else {
        currentRotY += currentSpinSpeed + dragVelocityX;
        dragVelocityX *= 0.92;
      }

      earthMesh.rotation.y = currentRotY;
      cageMesh.rotation.y = currentRotY;
      borderGroup.rotation.y = currentRotY;
      beaconGroup.rotation.y = currentRotY;

      // Subtle Bengaluru radar wave pulse
      var pulseProgress = (elapsedTime * 1.2) % 1.0;
      blrPulse.scale.setScalar(1.0 + pulseProgress * 2.0);
      blrPulseMat.opacity = Math.max(0, 0.85 * (1.0 - pulseProgress));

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
      }

      // Continuous, smooth orbital animation of the two electric-lime particles along their 3D paths
      var angle1 = (elapsedTime * 0.44) % (Math.PI * 2);
      var p1 = new THREE.Vector3(
        2.04 * Math.cos(angle1),
        2.04 * Math.sin(angle1),
        0
      );
      p1.applyEuler(orbit1Line.rotation);
      particle1.position.copy(p1);

      var angle2 = (elapsedTime * -0.32 + 2.2) % (Math.PI * 2);
      var p2 = new THREE.Vector3(
        2.14 * Math.cos(angle2),
        2.14 * Math.sin(angle2),
        0
      );
      p2.applyEuler(orbit2Line.rotation);
      particle2.position.copy(p2);

      renderer.render(scene, camera);
      animFrameId = requestAnimationFrame(render);
    }

    animFrameId = requestAnimationFrame(render);

    // Destroy cleanup
    function destroy() {
      if (animFrameId) {
        cancelAnimationFrame(animFrameId);
        animFrameId = null;
      }

      container.removeEventListener("pointerenter", onPointerEnter);
      container.removeEventListener("pointerleave", onPointerLeave);
      window.removeEventListener("pointermove", onPointerMove);
      window.removeEventListener("pointerup", onPointerUp);
      canvas.removeEventListener("pointerdown", onPointerDown);

      if (resizeObserver) resizeObserver.disconnect();
      else window.removeEventListener("resize", onResize);

      if (intersectionObserver) intersectionObserver.disconnect();

      if (hudOverlay && hudOverlay.parentNode) {
        hudOverlay.parentNode.removeChild(hudOverlay);
      }
      if (canvas.parentNode) canvas.parentNode.removeChild(canvas);
      renderer.dispose();
      sphereGeo.dispose();
      cageGeo.dispose();
      atmosGeo.dispose();
      orbit1Geo.dispose();
      orbit2Geo.dispose();
      blrPulseGeo.dispose();
      earthMat.dispose();
      cageMat.dispose();
      atmosMat.dispose();
      orbit1Mat.dispose();
      orbit2Mat.dispose();
      particle1Mat.dispose();
      particle2Mat.dispose();
      blrCoreMat.dispose();
      blrPulseMat.dispose();
      diffuseMap.dispose();
      normalMap.dispose();
      glowTex.dispose();
    }

    activeEarthInstance = {
      container: container,
      canvas: canvas,
      destroy: destroy,
    };

    return destroy;
  };

  function autoInit() {
    var wrapper =
      document.getElementById("realistic-earth-wrapper") ||
      document.querySelector(".framer-y2xzek-container");
    if (wrapper) {
      window.__initRealisticEarth(wrapper);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", autoInit);
  } else {
    autoInit();
  }

  var domObserver = new MutationObserver(function () {
    var wrapper =
      document.getElementById("realistic-earth-wrapper") ||
      document.querySelector(".framer-y2xzek-container");
    if (
      wrapper &&
      (!activeEarthInstance ||
        activeEarthInstance.container !== wrapper ||
        !wrapper.contains(activeEarthInstance.canvas))
    ) {
      autoInit();
    }
  });
  domObserver.observe(document.documentElement, {
    childList: true,
    subtree: true,
  });
})();
