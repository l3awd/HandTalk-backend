import asyncio
import base64
import json

import cv2
import websockets

WS_URL = "ws://localhost:8000/ws/hands"


def encode_frame_to_base64(frame) -> str:
    success, buffer = cv2.imencode(".jpg", frame)
    if not success:
        raise RuntimeError("Failed to encode webcam frame.")
    return base64.b64encode(buffer).decode("utf-8")


async def stream_webcam() -> None:
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not cap.isOpened():
        raise RuntimeError("Cannot open webcam.")

    async with websockets.connect(WS_URL, max_size=4 * 1024 * 1024) as websocket:
        print(f"Connected to {WS_URL}")
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    print("Failed to read frame from webcam.")
                    break

                frame_b64 = encode_frame_to_base64(frame)
                await websocket.send(json.dumps({"frame": frame_b64}))
                response = await websocket.recv()
                data = json.loads(response)

                if "error" in data:
                    print("Server error:", data["error"])
                else:
                    print(f"Detected hands: {data['hands_count']}")
                    h, w, _ = frame.shape
                    for hand in data.get("hands", []):
                        for landmark in hand.get("landmarks", []):
                            x = int(landmark["x"] * w)
                            y = int(landmark["y"] * h)
                            cv2.circle(frame, (x, y), 4, (0, 255, 0), -1)

                cv2.imshow("HandTalk Webcam Test", frame)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
        finally:
            cap.release()
            cv2.destroyAllWindows()


if __name__ == "__main__":
    asyncio.run(stream_webcam())

