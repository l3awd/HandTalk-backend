from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.services.hand_detector import HandDetector

router = APIRouter()
detector = HandDetector()


@router.websocket("/ws/hands")
async def hands_websocket(websocket: WebSocket) -> None:
    await websocket.accept()
    try:
        while True:
            payload = await websocket.receive_json()
            frame_base64 = payload.get("frame")

            if not frame_base64:
                await websocket.send_json({"error": "Missing 'frame' field in payload."})
                continue

            try:
                result = detector.detect_landmarks(frame_base64)
                await websocket.send_json(result)
            except Exception as exc:
                await websocket.send_json({"error": str(exc)})
    except WebSocketDisconnect:
        return

