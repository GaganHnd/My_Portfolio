import asyncio
import websockets
import json
import subprocess
import time
import base64
import urllib.request

ARTIFACT_DIR = '/Users/gaganhandral/.gemini/antigravity/brain/1d81cc67-63de-4a24-8d11-75da4f82f853'

async def test():
    port = 9301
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
    
    for _ in range(30):
        try:
            req = urllib.request.Request(f'http://localhost:{port}/json/list')
            resp = urllib.request.urlopen(req)
            targets = json.loads(resp.read())
            if targets:
                break
        except Exception:
            time.sleep(0.3)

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
        await send('Emulation.setDeviceMetricsOverride', {'width': 1440, 'height': 900, 'deviceScaleFactor': 1, 'mobile': False})
        await send('Page.navigate', {'url': 'http://localhost:8080/'})
        await asyncio.sleep(2.8)

        res = await send('Runtime.evaluate', {
            'expression': '''(() => {
                const box = document.querySelector('.hud-label-box');
                const line = document.querySelector('.hud-leader-line');
                const reticle = document.querySelector('.hud-reticle');
                const text = document.querySelector('.hud-label-text');
                const cs = window.getComputedStyle(box);
                const d = line ? line.getAttribute('d') : null;
                const parts = d ? d.split(' ') : [];
                const endX = parts.length >= 8 ? parseFloat(parts[6]) : null;
                const endY = parts.length >= 8 ? parseFloat(parts[7]) : null;

                return {
                    text: text ? text.textContent : null,
                    computedLeft: cs.left,
                    computedTop: cs.top,
                    lineD: d,
                    endX: endX,
                    endY: endY,
                    boxWidth: box ? box.offsetWidth : null,
                    boxHeight: box ? box.offsetHeight : null
                };
            })()''',
            'returnByValue': True
        })
        info = res.get('result', {}).get('value')
        print("Positions Check:", json.dumps(info, indent=2))

        # Capture screenshot
        shot = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-hud-pin-fixed-desktop.png', 'wb') as f:
            f.write(base64.b64decode(shot['data']))
        print("Captured verified-hud-pin-fixed-desktop.png")

        # Also test on mobile
        await send('Emulation.setDeviceMetricsOverride', {'width': 390, 'height': 844, 'deviceScaleFactor': 2, 'mobile': True})
        await asyncio.sleep(1.5)
        res_m = await send('Runtime.evaluate', {
            'expression': '''(() => {
                const box = document.querySelector('.hud-label-box');
                const line = document.querySelector('.hud-leader-line');
                const cs = window.getComputedStyle(box);
                return {
                    computedLeft: cs.left,
                    computedTop: cs.top,
                    lineD: line ? line.getAttribute('d') : null
                };
            })()''',
            'returnByValue': True
        })
        print("Mobile Positions Check:", json.dumps(res_m.get('result', {}).get('value'), indent=2))
        shot_m = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-hud-pin-fixed-mobile.png', 'wb') as f:
            f.write(base64.b64decode(shot_m['data']))
        print("Captured verified-hud-pin-fixed-mobile.png")

    proc.kill()

asyncio.run(test())
