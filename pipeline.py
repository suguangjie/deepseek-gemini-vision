"""
完整管线：图片 → Gemini 视觉描述 → DeepSeek 推理回答
"""

import os
from gemini_vision import GeminiVision
from deepseek_chat import DeepSeekChat


def analyze_image(
    image_path: str,
    question: str = "请详细描述这张图片的内容。",
    gemini_model: str = "gemini-2.5-flash",
    deepseek_model: str = "deepseek-chat"
) -> str:
    """
    一行代码搞定图片分析

    1. 用 Gemini 免费视觉 API 描述图片
    2. 将描述 + 问题发给 DeepSeek
    3. 返回 DeepSeek 的回答
    """
    # 获取 API Keys
    gemini_key = os.environ.get("GEMINI_API_KEY")
    deepseek_key = os.environ.get("DEEPSEEK_API_KEY")

    if not gemini_key:
        raise ValueError("请设置环境变量 GEMINI_API_KEY")
    if not deepseek_key:
        raise ValueError("请设置环境变量 DEEPSEEK_API_KEY")

    # Step 1: Gemini 描述图片
    vision = GeminiVision(api_key=gemini_key, model=gemini_model)
    image_description = vision.analyze(image_path)

    # Step 2: DeepSeek 基于描述回答
    chat = DeepSeekChat(api_key=deepseek_key, model=deepseek_model)

    system_prompt = (
        "你是一个多模态 AI 助手。用户会给你一张图片的文字描述和问题。"
        "请只根据提供的文字描述来回答问题。如果描述不足以回答问题，请如实说明。"
    )

    user_message = (
        f"【图片文字描述】\n{image_description}\n\n"
        f"【用户问题】\n{question}"
    )

    answer = chat.chat(system_prompt=system_prompt, user_message=user_message)

    return f"📷 图片描述:\n{image_description}\n\n💡 回答:\n{answer}"


# 便捷函数：只用 Gemini 看图片
def describe_image(image_path: str, model: str = "gemini-2.5-flash") -> str:
    """仅用 Gemini 描述图片内容"""
    gemini_key = os.environ.get("GEMINI_API_KEY")
    if not gemini_key:
        raise ValueError("请设置环境变量 GEMINI_API_KEY")
    vision = GeminiVision(api_key=gemini_key, model=model)
    return vision.analyze(image_path)
