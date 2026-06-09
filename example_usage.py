"""
使用示例
"""

import os
from pipeline import analyze_image, describe_image


def example_1_describe_only():
    """示例1：只用 Gemini 描述图片（免费）"""
    print("=" * 50)
    print("示例1: 纯 Gemini 视觉分析（免费）")
    print("=" * 50)
    result = describe_image(
        image_path="test_image.jpg",
        model="gemini-2.5-flash"
    )
    print(result)


def example_2_deepseek_answer():
    """示例2：Gemini 看图 + DeepSeek 回答"""
    print("=" * 50)
    print("示例2: Gemini 描述 + DeepSeek 推理")
    print("=" * 50)
    result = analyze_image(
        image_path="test_image.jpg",
        question="这张图片里有什么异常吗？如果有，请分析可能的原因。"
    )
    print(result)


def example_3_batch():
    """示例3：批量分析多张图片"""
    print("=" * 50)
    print("示例3: 批量分析")
    print("=" * 50)
    images = ["img1.jpg", "img2.jpg", "img3.jpg"]
    for img in images:
        if os.path.exists(img):
            desc = describe_image(img)
            print(f"\n--- {img} ---\n{desc}\n")


if __name__ == "__main__":
    # 运行前请确保设置了环境变量:
    # export GEMINI_API_KEY="your-key"
    # export DEEPSEEK_API_KEY="your-key"

    print("请选择一个示例运行（取消注释对应行）:")
    print("  example_1_describe_only()   # 仅 Gemini 描述")
    print("  example_2_deepseek_answer() # Gemini + DeepSeek")
    print("  example_3_batch()           # 批量分析")

    # 取消下面任意一行来运行:
    # example_1_describe_only()
    # example_2_deepseek_answer()
