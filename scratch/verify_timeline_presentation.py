import asyncio
import websockets
import json
import subprocess
import time
import base64
import urllib.request

ARTIFACT_DIR = '/Users/gaganhandral/.gemini/antigravity/brain/1d81cc67-63de-4a24-8d11-75da4f82f853'

async def verify():
    port = 9292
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
        await send('Page.navigate', {'url': 'http://localhost:8080/#timeline'})
        await asyncio.sleep(2.5)

        # Scroll to timeline so all entries are rendered and triggered
        await send('Runtime.evaluate', {
            'expression': '''(() => {
                const sec = document.getElementById('timeline');
                if (sec) {
                    sec.scrollIntoView({ behavior: 'instant', block: 'start' });
                }
            })()'''
        })
        await asyncio.sleep(1.0)

        # Inspect DOM details
        res = await send('Runtime.evaluate', {
            'expression': '''(() => {
                const sec = document.getElementById('timeline');
                const rows = Array.from(sec.querySelectorAll('.framer-eo0hx1, .framer-k237qi, .framer-mmnmw2'));
                return rows.map((r, i) => {
                    const num = r.querySelector('[data-framer-name^=\"tl-n-\"]')?.innerText?.trim();
                    const title = r.querySelector('[data-framer-name^=\"tl-r-\"]')?.innerText?.trim();
                    const meta = r.querySelector('.tl-meta')?.innerText?.trim();
                    const desc = r.querySelector('.tl-desc')?.innerText?.trim();
                    const items = Array.from(r.querySelectorAll('.tl-item')).map(li => li.innerText.trim());
                    const accents = Array.from(r.querySelectorAll('.tl-accent')).map(a => a.innerText.trim());
                    return { num, title, meta, desc, items, accents };
                });
            })()''',
            'returnByValue': True
        })
        timeline_info = res.get('result', {}).get('value', [])
        print("Timeline Entries Count:", len(timeline_info))
        for entry in timeline_info:
            print(f"--- Entry {entry['num']}: {entry['title']} ---")
            print("  Meta:", entry['meta'])
            print("  Desc:", entry['desc'])
            print("  Responsibilities:", len(entry['items']))
            for item in entry['items']:
                print("    -", item)
            print("  Accents:", entry['accents'])

        # Scroll to top of timeline for Screenshot 1: Heading + Entry 01 & 02
        await send('Runtime.evaluate', {
            'expression': '''(() => {
                const sec = document.getElementById('timeline');
                const top = window.scrollY + sec.getBoundingClientRect().top - 80;
                window.scrollTo({ top, behavior: 'instant' });
            })()'''
        })
        await asyncio.sleep(0.8)
        shot1 = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-timeline-desktop-1.png', 'wb') as f:
            f.write(base64.b64decode(shot1['data']))
        print("Captured verified-timeline-desktop-1.png")

        # Scroll down slightly for Screenshot 2: Entry 02 & 03
        await send('Runtime.evaluate', {
            'expression': '''(() => {
                const row2 = document.querySelector('.framer-k237qi');
                const top = window.scrollY + row2.getBoundingClientRect().top - 100;
                window.scrollTo({ top, behavior: 'instant' });
            })()'''
        })
        await asyncio.sleep(0.8)
        shot2 = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-timeline-desktop-2.png', 'wb') as f:
            f.write(base64.b64decode(shot2['data']))
        print("Captured verified-timeline-desktop-2.png")

        # Test hover on Entry 01
        hover_coords = await send('Runtime.evaluate', {
            'expression': '''(() => {
                const row1 = document.querySelector('.framer-eo0hx1');
                const rect = row1.getBoundingClientRect();
                return { x: rect.left + rect.width / 2, y: rect.top + rect.height / 2 };
            })()''',
            'returnByValue': True
        })
        coords = hover_coords.get('result', {}).get('value')
        if coords:
            await send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': coords['x'], 'y': coords['y']})
            await asyncio.sleep(0.5)
            shot_hover = await send('Page.captureScreenshot', {'format': 'png'})
            with open(f'{ARTIFACT_DIR}/verified-timeline-hover.png', 'wb') as f:
                f.write(base64.b64decode(shot_hover['data']))
            print("Captured verified-timeline-hover.png")

        # -------------------------------------------------------------
        # 2. Mobile Viewport (390 x 844)
        # -------------------------------------------------------------
        await send('Emulation.setDeviceMetricsOverride', {'width': 390, 'height': 844, 'deviceScaleFactor': 2, 'mobile': True})
        await asyncio.sleep(0.5)

        # Mobile Entry 01
        await send('Runtime.evaluate', {
            'expression': '''(() => {
                const row1 = document.querySelector('.framer-eo0hx1');
                if (row1) row1.scrollIntoView({ behavior: 'instant', block: 'start' });
            })()'''
        })
        await asyncio.sleep(0.8)
        shot_m1 = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-timeline-mobile-1.png', 'wb') as f:
            f.write(base64.b64decode(shot_m1['data']))
        print("Captured verified-timeline-mobile-1.png")

        # Mobile Entry 02
        await send('Runtime.evaluate', {
            'expression': '''(() => {
                const row2 = document.querySelector('.framer-k237qi');
                if (row2) row2.scrollIntoView({ behavior: 'instant', block: 'start' });
            })()'''
        })
        await asyncio.sleep(0.8)
        shot_m2 = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-timeline-mobile-2.png', 'wb') as f:
            f.write(base64.b64decode(shot_m2['data']))
        print("Captured verified-timeline-mobile-2.png")

        # Mobile Entry 03
        await send('Runtime.evaluate', {
            'expression': '''(() => {
                const row3 = document.querySelector('.framer-mmnmw2');
                if (row3) row3.scrollIntoView({ behavior: 'instant', block: 'start' });
            })()'''
        })
        await asyncio.sleep(0.8)
        shot_m3 = await send('Page.captureScreenshot', {'format': 'png'})
        with open(f'{ARTIFACT_DIR}/verified-timeline-mobile-3.png', 'wb') as f:
            f.write(base64.b64decode(shot_m3['data']))
        print("Captured verified-timeline-mobile-3.png")

    proc.kill()
    print("All verification steps completed successfully!")

asyncio.run(verify())
