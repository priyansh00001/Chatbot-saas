from pyngrok import ngrok
import time

# Start tunnel
tunnel = ngrok.connect(8000)
print(f"Public URL: {tunnel.public_url}")
print("Tunnel is running... Press Ctrl+C to stop")

# Keep tunnel alive
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Tunnel stopped")
    ngrok.disconnect(tunnel.public_url)