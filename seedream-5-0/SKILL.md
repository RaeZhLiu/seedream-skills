---
name: seedream-5-0
description: 火山引擎Seedream 5.0-lite图片生成技能。支持文生图、图生图、多图生成、tools工具调用等功能，专为Seedream 5.0-lite模型优化，提供突破性的创意表现和最高质量的细节。
license: Apache-2.0
tags: ["image-generation", "seedream", "volcengine", "ai-art"]
trigger:
  keywords: ["seedream5", "seedream 5", "seedream-5-0", "seedream-5-0-lite", "5.0图片生成", "doubao-seedream-5-0-lite"]
---

# Seedream 5.0-lite 图片生成技能

## 功能说明

本技能专为火山引擎Seedream 5.0-lite模型设计，提供完整的图片生成功能：

- **文生图**：根据文字描述生成单张或多张图片
- **图生图**：基于参考图片进行风格转换或内容修改
- **多图生图**：结合多张参考图片生成新图片
- **批量生成**：一次请求生成多张图片（最多15张）
- **无水印生成**：支持生成不带水印的图片
- **多种输出格式**：支持PNG和JPEG格式（仅5.0-lite支持自定义）
- **Tools工具支持**：支持联网搜索等工具（仅5.0-lite支持）

## 模型信息

- **模型名称**：`doubao-seedream-5-0-lite`
- **发布时间**：2026年
- **特点**：
  - 突破性的创意表现
  - 超高质量的细节
  - 最丰富的风格多样性
  - 完美处理各种复杂场景
  - 完美支持中文提示词
  - **唯一支持 tools 和 output_format 参数的版本** ⭐

## 重要提示

根据官方接口文档：
- ✅ **Seedream 5.0-lite** 是唯一支持 `tools` 和 `output_format` 参数的版本
- ❌ **Seedream 4.0/4.5** 不支持 `tools` 和 `output_format` 参数

## 使用方法

### 基本使用（文生图）

```bash
python scripts/seedream_5_0_lite.py -p "一只可爱的小猫在花园里玩耍"
```

### 指定尺寸

```bash
python scripts/seedream_5_0_lite.py -p "美丽的日落" -s 2048x2048
```

### 生成多张图片

```bash
python scripts/seedream_5_0_lite.py -p "生成3张可爱的小狗图片" -g --max-images 3
```

### 图生图（基于参考图片）

```bash
python scripts/seedream_5_0_lite.py -p "把这张图片转换成动漫风格" -i "https://example.com/image.jpg"
```

### 无水印+PNG格式（仅5.0-lite支持）

```bash
python scripts/seedream_5_0_lite.py -p "一张漂亮的风景画" --no-watermark --output-format png
```

### 启用联网搜索工具（仅5.0-lite支持）

```bash
python scripts/seedream_5_0_lite.py -p "2026年最新款手机" --web-search
```

## 命令行选项

| 选项 | 简写 | 说明 | 默认值 |
|------|------|------|--------|
| `--prompt` | `-p` | 图片描述文字（必填） | - |
| `--size` | `-s` | 图片尺寸 | `2048x2048` |
| `--image` | `-i` | 单张参考图片URL | - |
| `--images` | - | 多张参考图片URL（空格分隔） | - |
| `--group` | `-g` | 启用批量图片生成 | `false` |
| `--max-images` | - | 批量生成的最大图片数 | `15` |
| `--output-format` | - | 输出格式：`png` 或 `jpeg`（仅5.0-lite支持） | `jpeg` |
| `--response-format` | - | 响应格式：`url` 或 `b64_json` | `url` |
| `--stream` | - | 启用流式输出 | `false` |
| `--web-search` | - | 启用联网搜索工具（仅5.0-lite支持） | `false` |
| `--optimize-prompt-mode` | - | 提示词优化模式：`standard` | - |
| `--timeout` | `-t` | 超时时间（秒） | `600` |
| `--no-watermark` | - | 禁用水印 | `false` |

## 图片尺寸说明

支持以下尺寸格式：

- **分辨率级别**：`2K`、`3K`
- **精确尺寸**：如 `2048x2048`、`2384x1728`
- **总像素范围**：[3686400, 10404496]
- **宽高比范围**：[1/16, 16]
- **推荐尺寸**：`2048x2048`（正方形）

## 环境变量配置

使用前请确保配置以下环境变量：

```bash
# 必填：API密钥
export MODEL_IMAGE_API_KEY="your-api-key-here"
# 或使用
export MODEL_AGENT_API_KEY="your-api-key-here"

# 可选：API基础地址（默认已配置）
export MODEL_IMAGE_API_BASE="https://ark.cn-beijing.volces.com/api/v3"
```

## Python API使用

除了命令行，也可以在Python代码中直接调用：

```python
import asyncio
from seedream_5_0_lite import seedream_5_0_lite_generate

async def main():
    # 文生图
    result = await seedream_5_0_lite_generate([
        {
            "prompt": "一只可爱的小猫",
            "size": "2048x2048",
            "watermark": False,
            "output_format": "png"
        }
    ])
    
    print(result)

asyncio.run(main())
```

### 使用联网搜索工具（仅5.0-lite支持）

```python
result = await seedream_5_0_lite_generate([
    {
        "prompt": "2026年最新款手机",
        "size": "2048x2048",
        "tools": [{"type": "web_search"}]
    }
])
```

## 提示词技巧

### 中文提示词示例

- `"一幅中国山水画，水墨风格，高清细节"`
- `"未来科技城市场景，赛博朋克风格，霓虹灯光"`
- `"一只可爱的柯基犬在草地上奔跑，阳光明媚"`

### 英文提示词示例

- `"A beautiful sunset over the ocean, cinematic lighting"`
- `"A cute robot cat in a futuristic city"`
- `"Professional portrait photo, studio lighting, 8K"`

### 高级提示词结构

```
[主体描述] + [风格/艺术流派] + [光线/氛围] + [画质/分辨率]
```

例如：
`"一只可爱的猫咪，宫崎骏动画风格，柔和的自然光，高清2K分辨率"`

## 版本对比

### Seedream 5.0-lite 的核心优势

- **突破性的创意表现**：在创意和想象力方面有显著提升，能够生成更具创意的作品
- **超高质量的细节**：在纹理、光影、材质等细节方面达到新的高度
- **最丰富的风格多样性**：支持更广泛的艺术风格和表现形式
- **完美处理复杂场景**：对多元素、复杂构图的场景处理能力显著提升
- **唯一支持 Tools**：支持联网搜索等工具调用 ⭐
- **唯一支持自定义输出格式**：支持 PNG 和 JPEG 格式选择 ⭐
- **推荐首选**：不确定选择哪个版本时，直接使用5.0-lite版本！

## 常见问题

### Q: 生成的图片不符合预期怎么办？
A: 尝试调整提示词，添加更多细节描述，或调整图片尺寸。

### Q: 可以生成多少张图片？
A: 单次请求最多15张图片。如需更多，请分批请求。

### Q: 生成的URL有效期是多久？
A: URL格式的返回结果有效期为24小时，建议及时下载保存。

### Q: 支持哪些参考图片格式？
A: 支持常见的图片格式（JPG、PNG等），可以通过URL或Base64提供。

### Q: 为什么只有5.0-lite支持tools和output_format？
A: 根据官方接口文档，这是5.0-lite版本的专属功能，4.0和4.5版本不支持这些参数。

## 技术支持

如遇到问题，请检查：
1. API密钥是否正确配置
2. 网络连接是否正常
3. 提示词是否符合要求
4. 参考图片URL是否可访问

---

**推荐**：不确定选哪个版本时，直接用5.0-lite！

**注意**：使用本技能请遵守火山引擎的服务条款和相关法律法规。
