import asyncio
import websockets
import json
import subprocess
import time
import urllib.request
import base64

ARTIFACT_DIR = '/Users/gaganhandral/.gemini/antigravity/brain/1d81cc67-63de-4a24-8d11-75da4f82f853'

async def verify():
    port = 9299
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
            if targets: break
        except Exception:
            time.sleep(0.2)
            
    ws_url = targets[0]['webSocketDebuggerUrl']
    async with websockets.connect(ws_url) as ws:
        msg_id = 0
        async def send(method, params=None):
            nonlocal msg_id
            msg_id += 1
            await ws.send(json.dumps({'id': msg_id, 'method': method, 'params': params or {}}))
            while True:
                r = json.loads(await ws.recv())
                if r.get('id') == msg_id: return r.get('result', {})
                
        await send('Page.enable')
        await send('Runtime.enable')
        # iPhone 14 Pro Mobile Viewport (393 x 852)
        await send('Emulation.setDeviceMetricsOverride', {'width': 393, 'height': 852, 'deviceScaleFactor': 2, 'mobile': True})
        await send('Page.navigate', {'url': 'http://localhost:8080/'})
        
        # Wait for typewriter full text
        await asyncio.sleep(2.6)
        res = await send('Runtime.evaluate', {
            'expression': '''(() => {
                const text = document.querySelector(".hud-label-text")?.textContent;
                const box = document.querySelector(".hud-label-box")?.getBoundingClientRect();
                return JSON.stringify({
                    text: text,
                    box: { left: box?.left, top: box?.top, width: box?.width, height: box?.height, right: box?.right }
                });
            })()'''
        })
        print("Mobile state:", res.get('result', {}).get('value'))
        
        shot = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f"{ARTIFACT_DIR}/verified-hud-typewriter-mobile.png", "wb") as f:
            f.write(base64.b64decode(shot['data']))

    proc.kill()
    print("Mobile verification completed!")

asyncio.run(verify())
