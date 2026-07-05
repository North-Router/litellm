import asyncio
import sys
import os
import subprocess

# Set Windows event loop policy BEFORE importing anything else
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

os.environ['PYTHONIOENCODING'] = 'utf-8'

async def main():
    import uvicorn
    from litellm.proxy.proxy_server import app
    config = uvicorn.Config(app, host="0.0.0.0", port=4000, log_level="info")
    server = uvicorn.Server(config)
    await server.serve()

if __name__ == "__main__":
    # Create a new process group on Windows to prevent signal propagation
    if sys.platform == 'win32':
        import ctypes
        ctypes.windll.kernel32.SetConsoleCtrlHandler(None, 1)  # Ignore Ctrl+C
    
    asyncio.run(main())
