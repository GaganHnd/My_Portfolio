import asyncio
import websockets
import json
import subprocess
import time
import urllib.request

async def test_refresh():
    port = 9302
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

        # Test Case 1: Direct navigation to URL containing '#about'
        print("Test 1: Navigate to http://localhost:8080/#about")
        await send('Page.navigate', {'url': 'http://localhost:8080/#about'})
        await asyncio.sleep(2.0)

        res1 = await send('Runtime.evaluate', {
            'expression': '''(() => ({
                scrollY: window.scrollY,
                hash: window.location.hash,
                pathname: window.location.pathname
            }))()''',
            'returnByValue': True
        })
        print("  State after loading #about:", res1.get('result', {}).get('value'))

        # Test Case 2: User scrolls down to 1500px, then presses Refresh (Page.reload)
        print("\nTest 2: User scrolls to 1500px and reloads page")
        await send('Runtime.evaluate', {
            'expression': '''(() => {
                window.scrollTo({ top: 1500, behavior: 'instant' });
            })()'''
        })
        await asyncio.sleep(0.5)

        # Trigger Page.reload
        await send('Page.reload')
        await asyncio.sleep(2.0)

        res2 = await send('Runtime.evaluate', {
            'expression': '''(() => ({
                scrollY: window.scrollY,
                hash: window.location.hash
            }))()''',
            'returnByValue': True
        })
        print("  State after page reload (refresh):", res2.get('result', {}).get('value'))

    proc.kill()
    print("\nRefresh verification completed!")

asyncio.run(test_refresh())
