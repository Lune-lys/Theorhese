"""
Simple HTTP relay: forwards /status and /vibrate to ESP32 on local network.
Runs on S's machine. Cloudflare tunnel points here. VPS MCP server calls through tunnel.
"""

import os

os.environ["NO_PROXY"] = "192.168.10.171,192.168.0.0/16,localhost,127.0.0.1"
os.environ["no_proxy"] = "192.168.10.171,192.168.0.0/16,localhost,127.0.0.1"
os.environ.pop("HTTP_PROXY", None)
os.environ.pop("HTTPS_PROXY", None)
os.environ.pop("http_proxy", None)
os.environ.pop("https_proxy", None)

import httpx
from starlette.applications import Starlette
from starlette.responses import JSONResponse, PlainTextResponse
from starlette.routing import Route
import uvicorn

ESP32_URL = os.environ.get("ESP32_URL", "http://192.168.10.171")


def make_client(timeout=10.0):
    return httpx.AsyncClient(timeout=timeout)


async def relay_status(request):
    async with make_client(10.0) as client:
        try:
            url = f"{ESP32_URL}/status"
            print(f"[relay] GET {url}")
            resp = await client.get(url)
            print(f"[relay] got {resp.status_code}")
            return JSONResponse(resp.json())
        except Exception as e:
            print(f"[relay] error: {type(e).__name__}: {e}")
            return JSONResponse({"error": f"{type(e).__name__}: {e}"}, status_code=502)


async def relay_vibrate(request):
    body = await request.json()
    async with make_client(15.0) as client:
        try:
            resp = await client.post(f"{ESP32_URL}/vibrate", json=body)
            return JSONResponse(resp.json())
        except Exception as e:
            return JSONResponse({"error": str(e)}, status_code=502)


async def relay_root(request):
    return PlainTextResponse("Théorhèse relay alive")


app = Starlette(routes=[
    Route("/", relay_root),
    Route("/status", relay_status),
    Route("/vibrate", relay_vibrate, methods=["POST"]),
])

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=3006)
