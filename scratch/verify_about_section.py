import asyncio
import websockets
import json
import subprocess
import time
import base64
import urllib.request

ARTIFACT_DIR = '/Users/gaganhandral/.gemini/antigravity/brain/1d81cc67-63de-4a24-8d11-75da4f82f853'

async def verify():
    port = 9277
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
            cmd = {'id': msg_id, 'method': method, 'params': params or {}}
            await ws.send(json.dumps(cmd))
            while True:
                r = json.loads(await ws.recv())
                if r.get('id') == cmd['id']:
                    return r.get('result', {})

        await send('Page.enable')
        await send('Runtime.enable')
        await send('Emulation.setDeviceMetricsOverride', {'width': 1440, 'height': 900, 'deviceScaleFactor': 1, 'mobile': False})
        await send('Page.navigate', {'url': 'http://localhost:8080/#about'})
        await asyncio.sleep(2.5)

        # Inspect DOM & styles
        res = await send('Runtime.evaluate', {
            'expression': '''(() => {
                const statement = document.querySelector('[data-framer-name="statement"]');
                const bio = document.querySelector('[data-framer-name="bio"]');
                const marks = statement ? Array.from(statement.querySelectorAll('mark')).map(m => ({
                    text: m.innerText.trim(),
                    bg: window.getComputedStyle(m).backgroundColor,
                    color: window.getComputedStyle(m.querySelector('span') || m).color
                })) : [];

                return {
                    statementText: statement ? statement.innerText.trim().replace(/\\n/g, ' ') : null,
                    marks,
                    bioText: bio ? bio.innerText.trim() : null
                };
            })()''',
            'returnByValue': True
        })
        info = res.get('result', {}).get('value', {})
        print("Statement Text:", info.get('statementText'))
        print("Statement Marks:", info.get('marks'))
        print("Bio Text:", info.get('bioText'))

        # Scroll to about statement nicely
        await send('Runtime.evaluate', {
            'expression': '''(() => {
                const sec = document.getElementById('about');
                if (sec) sec.scrollIntoView({ behavior: 'instant', block: 'start' });
            })()'''
        })
        await asyncio.sleep(1.0)
        shot1 = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-about-desktop.png', 'wb') as f:
            f.write(base64.b64decode(shot1['data']))
        print("Captured verified-about-desktop.png")

        # Mobile Viewport (390px)
        await send('Emulation.setDeviceMetricsOverride', {'width': 390, 'height': 844, 'deviceScaleFactor': 2, 'mobile': True})
        await send('Runtime.evaluate', {
            'expression': '''(() => {
                const sec = document.getElementById('about');
                if (sec) sec.scrollIntoView({ behavior: 'instant', block: 'start' });
            })()'''
        })
        await asyncio.sleep(1.0)
        shot2 = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-about-mobile.png', 'wb') as f:
            f.write(base64.b64decode(shot2['data']))
        print("Captured verified-about-mobile.png")

    proc.kill()
    print("Verification complete!")

asyncio.run(verify())
