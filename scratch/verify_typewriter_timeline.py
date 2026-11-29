import asyncio
import websockets
import json
import subprocess
import time
import urllib.request
import base64

ARTIFACT_DIR = '/Users/gaganhandral/.gemini/antigravity/brain/1d81cc67-63de-4a24-8d11-75da4f82f853'

async def verify():
    port = 9298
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
        await send('Emulation.setDeviceMetricsOverride', {'width': 1440, 'height': 900, 'deviceScaleFactor': 1, 'mobile': False})
        await send('Page.navigate', {'url': 'http://localhost:8080/'})
        
        async def capture_state(label):
            res = await send('Runtime.evaluate', {
                'expression': '''(() => {
                    const text = document.querySelector(".hud-label-text")?.textContent;
                    const reticle = document.querySelector(".hud-reticle");
                    const line = document.querySelector(".hud-leader-line");
                    const box = document.querySelector(".hud-label-box");
                    const pulse = document.querySelector(".hud-pin-pulse");
                    return JSON.stringify({
                        text: text,
                        reticle: {
                            x: reticle?.getAttribute("x"),
                            y: reticle?.getAttribute("y"),
                            w: reticle?.getAttribute("width"),
                            h: reticle?.getAttribute("height"),
                            opacity: reticle?.style.opacity
                        },
                        lineOffset: line?.style.strokeDashoffset,
                        lineD: line?.getAttribute("d"),
                        boxLeft: box?.style.left,
                        boxTop: box?.style.top,
                        boxOpacity: box?.style.opacity,
                        pulseR: pulse?.getAttribute("r"),
                        pulseOpacity: pulse?.style.opacity
                    });
                })()'''
            })
            val = json.loads(res.get('result', {}).get('value', '{}'))
            print(f"[{label}] Text: '{val.get('text')}' | Reticle size: {val.get('reticle', {}).get('w')} | Box Opacity: {val.get('boxOpacity')} | Pulse r: {val.get('pulseR')} (op: {val.get('pulseOpacity')})")
            return val

        # Sample at various points
        await asyncio.sleep(0.3)
        await capture_state("0.3s (Pin Dropping)")

        await asyncio.sleep(0.4)
        await capture_state("0.7s (Pin Impact / Pulse)")

        await asyncio.sleep(0.4)
        await capture_state("1.1s (Line & Box Reveal)")

        await asyncio.sleep(0.5)
        await capture_state("1.6s (Typewriter Mid-way)")

        # Capture a screenshot during typewriter typing
        shot = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f"{ARTIFACT_DIR}/verified-hud-typewriter-mid.png", "wb") as f:
            f.write(base64.b64decode(shot['data']))

        await asyncio.sleep(0.8)
        await capture_state("2.4s (Typewriter Complete)")

        # Capture a screenshot with full typewriter text
        shot = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f"{ARTIFACT_DIR}/verified-hud-typewriter-full.png", "wb") as f:
            f.write(base64.b64decode(shot['data']))

        await asyncio.sleep(4.0)
        await capture_state("6.4s (Erase / Backspacing)")

        await asyncio.sleep(1.0)
        await capture_state("7.4s (Cycle 2 Retype)")

    proc.kill()
    print("Timeline verification completed!")

asyncio.run(verify())
