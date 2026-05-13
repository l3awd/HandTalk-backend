import base64
from typing import Any

import cv2
import mediapipe as mp
import numpy as np


class HandDetector:
    def __init__(
        self,
        max_num_hands: int = 2,
        min_detection_confidence: float = 0.5,
        min_tracking_confidence: float = 0.5,
    ) -> None:
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )

    @staticmethod
    def _decode_base64_image(frame_base64: str) -> np.ndarray:
        if "," in frame_base64:
            frame_base64 = frame_base64.split(",", 1)[1]
        image_bytes = base64.b64decode(frame_base64)
        image_array = np.frombuffer(image_bytes, dtype=np.uint8)
        image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)
        if image is None:
            raise ValueError("Invalid image frame received.")
        return image

    def detect_landmarks(self, frame_base64: str) -> dict[str, Any]:
        frame = self._decode_base64_image(frame_base64)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)

        hands_data: list[dict[str, Any]] = []
        if results.multi_hand_landmarks and results.multi_handedness:
            for hand_landmarks, handedness in zip(
                results.multi_hand_landmarks, results.multi_handedness
            ):
                landmarks = [
                    {"id": idx, "x": lm.x, "y": lm.y, "z": lm.z}
                    for idx, lm in enumerate(hand_landmarks.landmark)
                ]
                hands_data.append(
                    {
                        "label": handedness.classification[0].label,
                        "score": handedness.classification[0].score,
                        "landmarks": landmarks,
                    }
                )

        return {"hands_count": len(hands_data), "hands": hands_data}

