import asyncio
import websockets
import json
import subprocess
import time
import base64
import urllib.request

ARTIFACT_DIR = '/Users/gaganhandral/.gemini/antigravity/brain/1d81cc67-63de-4a24-8d11-75da4f82f853'

async def verify():
    port = 9296
    subprocess.run(['pkill', '-f', f'remote-debugging-port={port}'], capture_output=True)
    time.sleep(0.3)
    proc = subprocess.Popen([
        '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
        '--headless=new',
        '--use-gl=angle',
        '--enable-webgl',
        f'--remote-debugging-port={port}',
        '--hide-scrollbars'
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    targets = []
    for _ in range(30):
        try:
            req = urllib.request.Request(f'http://localhost:{port}/json/list')
            resp = urllib.request.urlopen(req)
            targets = json.loads(resp.read())
            if targets:
                break
        except Exception:
            time.sleep(0.3)

    if not targets:
        print("Failed to connect to headless Chrome")
        proc.kill()
        return

    ws_url = targets[0]['webSocketDebuggerUrl']
    async with websockets.connect(ws_url) as ws:
        msg_id = 0
        async def send(method, params=None):
            nonlocal msg_id
            msg_id += 1
            await ws.send(json.dumps({'id': msg_id, 'method': method, 'params': params or {}}))
            while True:
                r = json.loads(await ws.recv())
                if r.get('id') == msg_id:
                    return r.get('result', {})

        await send('Page.enable')
        await send('Runtime.enable')

        # -------------------------------------------------------------
        # 1. Desktop Viewport (1440 x 900)
        # -------------------------------------------------------------
        await send('Emulation.setDeviceMetricsOverride', {'width': 1440, 'height': 900, 'deviceScaleFactor': 1, 'mobile': False})
        await send('Page.navigate', {'url': 'http://localhost:8080/'})
        await asyncio.sleep(2.0)

        # Inspect HUD DOM and animation
        res = await send('Runtime.evaluate', {
            'expression': '''(() => {
                const overlay = document.querySelector('.earth-hud-callout');
                const reticle = overlay ? overlay.querySelector('.hud-reticle') : null;
                const line = overlay ? overlay.querySelector('.hud-leader-line') : null;
                const box = overlay ? overlay.querySelector('.hud-label-box') : null;
                const text = overlay ? overlay.querySelector('.hud-label-text') : null;
                return {
                    overlayExists: !!overlay,
                    isVisible: overlay ? overlay.classList.contains('hud-visible') : false,
                    reticleRect: reticle ? {
                        x: reticle.getAttribute('x'),
                        y: reticle.getAttribute('y'),
                        w: reticle.getAttribute('width'),
                        h: reticle.getAttribute('height')
                    } : null,
                    lineD: line ? line.getAttribute('d') : null,
                    lineDashOffset: line ? line.style.strokeDashoffset : null,
                    boxStyle: box ? {
                        left: box.style.left,
                        top: box.style.top,
                        opacity: box.style.opacity,
                        transform: box.style.transform
                    } : null,
                    textContent: text ? text.textContent : null
                };
            })()''',
            'returnByValue': True
        })
        info = res.get('result', {}).get('value')
        print("Desktop HUD State at 2.0s:", info)

        # Wait a little more for typewriter to finish typing "BASED IN BENGALURU"
        await asyncio.sleep(1.2)

        res2 = await send('Runtime.evaluate', {
            'expression': '''(() => {
                const text = document.querySelector('.hud-label-text');
                const box = document.querySelector('.hud-label-box');
                const line = document.querySelector('.hud-leader-line');
                return {
                    text: text ? text.textContent : null,
                    boxOpacity: box ? box.style.opacity : null,
                    lineD: line ? line.getAttribute('d') : null,
                    lineOffset: line ? line.style.strokeDashoffset : null
                };
            })()''',
            'returnByValue': True
        })
        print("Desktop HUD State at 3.2s:", res2.get('result', {}).get('value'))

        # Capture Desktop Screenshot
        shot1 = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-hud-pin-desktop.png', 'wb') as f:
            f.write(base64.b64decode(shot1['data']))
        print("Captured verified-hud-pin-desktop.png")

        # -------------------------------------------------------------
        # 2. Mobile Viewport (390 x 844)
        # -------------------------------------------------------------
        await send('Emulation.setDeviceMetricsOverride', {'width': 390, 'height': 844, 'deviceScaleFactor': 2, 'mobile': True})
        await asyncio.sleep(2.0)

        res_m = await send('Runtime.evaluate', {
            'expression': '''(() => {
                const text = document.querySelector('.hud-label-text');
                const box = document.querySelector('.hud-label-box');
                const line = document.querySelector('.hud-leader-line');
                const reticle = document.querySelector('.hud-reticle');
                const boxRect = box ? box.getBoundingClientRect() : null;
                return {
                    text: text ? text.textContent : null,
                    boxRect,
                    isInsideViewport: boxRect ? (boxRect.right <= window.innerWidth && boxRect.left >= 0) : false
                };
            })()''',
            'returnByValue': True
        })
        print("Mobile HUD State:", res_m.get('result', {}).get('value'))

        shot_m = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-hud-pin-mobile.png', 'wb') as f:
            f.write(base64.b64decode(shot_m['data']))
        print("Captured verified-hud-pin-mobile.png")

    proc.kill()
    print("Verification completed successfully!")

asyncio.run(verify())
