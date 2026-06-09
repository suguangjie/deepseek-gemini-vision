# 🧠 DeepSeek + 免费 Gemini 视觉方案

> 用 DeepSeek 做大脑，用 Gemini 免费视觉 API 做眼睛 —— 零成本搭建你的多模态 AI 助手。

## 💡 核心想法

DeepSeek 很强，但它目前不支持图片输入。而 Google 的 **Gemini 2.5 Flash** 提供了免费的视觉 API，可以用来识别图片内容。

**把它们串起来：**

```
用户发图片 → Gemini 视觉（免费）转文字描述 → DeepSeek 做推理/对话
```

这样你就拥有了一个支持图片的多模态 AI，而且 **成本为零**。

## 🔧 工作原理

1. 用户上传图片
2. 调用 Gemini Vision API（免费层）生成图片的文字描述
3. 将描述 + 用户问题一起发给 DeepSeek
4. DeepSeek 基于文字描述进行理解和回答

## 🚀 快速开始

### 1. 获取免费 API Key

| 服务 | 地址 | 说明 |
|------|------|------|
| Gemini Vision | [Google AI Studio](https://aistudio.google.com/) | 免费层每天1500次请求 |
| DeepSeek | [platform.deepseek.com](https://platform.deepseek.com/) | 价格极低 |

### 2. 安装

```bash
pip install -r requirements.txt
```

### 3. 设置环境变量

```bash
export GEMINI_API_KEY="your-gemini-api-key"
export DEEPSEEK_API_KEY="your-deepseek-api-key"
```

### 4. 运行

```bash
python example_usage.py
```

## 📁 项目结构

```
deepseek-gemini-vision/
├── README.md           # 本文件
├── gemini_vision.py    # Gemini Vision API 封装
├── deepseek_chat.py    # DeepSeek API 封装
├── pipeline.py         # 完整管线：图片 → 描述 → DeepSeek
├── example_usage.py    # 使用示例
└── requirements.txt    # 依赖
```

## 💻 代码示例

```python
from pipeline import analyze_image

# 一行代码：分析图片并用 DeepSeek 回答
result = analyze_image(
    image_path="your_photo.jpg",
    question="这张图片里有什么？请用中文描述。"
)
print(result)
```

## 📊 适用场景

- 🪵 木材/植物/文物照片鉴定
- 🏥 医学影像初步筛查
- 📸 照片内容问答
- 🔍 工业质检辅助
- 🎓 教育中的图像理解
- 🛒 商品图片信息提取

## ⚠️ 注意事项

- Gemini 免费 API 有速率限制（约1500次/天），商用请确认 [Google AI Studio 使用条款](https://ai.google.dev/terms)
- 建议加入请求缓存，避免重复分析同一张图
- 图片建议压缩到 1024px 以内，节省延迟

## 🤝 贡献

欢迎提交 Issue 和 PR！如果你基于这个方案做出了有趣的东西，也欢迎分享。

## 📄 License

MIT
