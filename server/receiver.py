import asyncio
import websockets

async def handler(websocket):
    print("Connection established.")
    csv_data = await websocket.recv()
    with open("received_data.csv", "w", encoding="utf-8") as f:
        f.write(csv_data)
    print("Data received and saved as CSV.")

async def main():
    async with websockets.serve(handler, "localhost", 8765):
        print("WebSocket server started at ws://localhost:8765")
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    asyncio.run(main())
