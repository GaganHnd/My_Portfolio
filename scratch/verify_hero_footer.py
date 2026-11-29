import asyncio
import websockets
import json
import subprocess
import time
import base64
import urllib.request

ARTIFACT_DIR = '/Users/gaganhandral/.gemini/antigravity/brain/1d81cc67-63de-4a24-8d11-75da4f82f853'

async def verify():
    port = 9280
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

        # 1. Desktop 1440x900
        await send('Emulation.setDeviceMetricsOverride', {'width': 1440, 'height': 900, 'deviceScaleFactor': 1, 'mobile': False})
        await send('Page.navigate', {'url': 'http://localhost:8080/'})
        await asyncio.sleep(2.5)

        # Inspect values
        res = await send('Runtime.evaluate', {
            'expression': '''(() => {
                const roles = document.querySelector('[data-framer-name=\"roles\"]');
                const heroStatus = document.querySelector('.hero-status-typographic-pill') || document.querySelector('.hero-status-content');
                return {
                    rolesText: roles ? roles.innerText.trim() : null,
                    heroStatusText: heroStatus ? heroStatus.innerText.replace(/\\n/g, ' ') : null,
                    heroStatusHTML: heroStatus ? heroStatus.innerHTML : null
                };
            })()''',
            'returnByValue': True
        })
        info = res.get('result', {}).get('value', {})
        print("Desktop values:")
        print("  Roles (bottom-left):", info.get('rolesText'))
        print("  Status (bottom-right):", info.get('heroStatusText'))
        print("  Status HTML:", info.get('heroStatusHTML'))

        # Scroll so bottom of hero is clearly visible
        await send('Runtime.evaluate', {
            'expression': '''(() => {
                window.scrollTo({ top: 380, behavior: 'instant' });
            })()'''
        })
        await asyncio.sleep(1.0)
        shot1 = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-hero-footer-desktop.png', 'wb') as f:
            f.write(base64.b64decode(shot1['data']))
        print("Captured verified-hero-footer-desktop.png")

        # 2. Mobile 390x844
        await send('Emulation.setDeviceMetricsOverride', {'width': 390, 'height': 844, 'deviceScaleFactor': 2, 'mobile': True})
        await asyncio.sleep(0.5)
        # Scroll down slightly to show hero bottom on mobile
        await send('Runtime.evaluate', {
            'expression': '''(() => {
                const roles = document.querySelector('[data-framer-name=\"roles\"]');
                if (roles) roles.scrollIntoView({ behavior: 'instant', block: 'center' });
            })()'''
        })
        await asyncio.sleep(1.0)
        shot2 = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-hero-footer-mobile.png', 'wb') as f:
            f.write(base64.b64decode(shot2['data']))
        print("Captured verified-hero-footer-mobile.png")

    proc.kill()
    print("Verification completed successfully!")

asyncio.run(verify())
