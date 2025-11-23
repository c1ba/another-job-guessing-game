import asyncio
import os

from aiohttp import web

from websocket import WebSocket

websocket_instance = WebSocket()

async def on_http_connection(request):
    return web.Response(text="OK")

async def main():
    print('Instatiating web server...')
    
    # HTTP server
    app = web.Application()
    app.router.add_get("/", on_http_connection)

    # WebSocket server within HTTP server route
    app.router.add_get('/ws', websocket_instance.on_ws_connection)

    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", PORT)
    await site.start()

    print(f"Server running on port {PORT}")
    await asyncio.Future()  # Run forever


if __name__ == "__main__":
    PORT = int(os.environ.get("PORT", 8765))
    asyncio.run(main())
