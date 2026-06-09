"""
Gemini Vision API 封装
使用 Google Gemini 免费视觉模型分析图片
"""

import base64
import json
from pathlib import Path
from typing import Optional
import requests


class GeminiVision:
    """Gemini 视觉分析客户端"""

    BASE_URL = "https://generativelanguage.googleapis.com/v1beta/models"

    def __init__(
        self,
        api_key: str,
        model: str = "gemini-2.5-flash"
    ):
        self.api_key = api_key
        self.model = model
        self.url = f"{self.BASE_URL}/{model}:generateContent"

    def analyze(
        self,
        image_path: str,
        prompt: str = "请详细描述这张图片的内容。",
        max_tokens: int = 1024
    ) -> str:
        """分析本地图片并返回文字描述"""
        if not Path(image_path).exists():
            raise FileNotFoundError(f"图片不存在: {image_path}")

        image_data = self._encode_image(image_path)
        mime_type = self._get_mime_type(image_path)

        payload = {
            "contents": [{
                "parts": [
                    {"inlineData": {"mimeType": mime_type, "data": image_data}},
                    {"text": prompt}
                ]
            }],
            "generationConfig": {"maxOutputTokens": max_tokens}
        }

        response = requests.post(
            f"{self.url}?key={self.api_key}",
            json=payload,
            timeout=30
        )
        response.raise_for_status()

        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]

    @staticmethod
    def _encode_image(image_path: str) -> str:
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")

    @staticmethod
    def _get_mime_type(image_path: str) -> str:
        ext = Path(image_path).suffix.lower()
        mime_map = {
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".png": "image/png",
            ".gif": "image/gif",
            ".webp": "image/webp",
            ".bmp": "image/bmp"
        }
        return mime_map.get(ext, "image/jpeg")
