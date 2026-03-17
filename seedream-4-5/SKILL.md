---
name: seedream-4-5
description: 火山引擎Seedream 4.5图片生成技能。支持文生图、图生图、多图生成等功能，专为Seedream 4.5模型优化，提供更强的细节表现和复杂场景处理能力。
license: Apache-2.0
tags: ["image-generation", "seedream", "volcengine", "ai-art"]
trigger:
  keywords: ["seedream4.5", "seedream 4.5", "seedream-4-5", "4.5图片生成", "doubao-seedream-4-5"]
---

# Seedream 4.5 图片生成技能

## 功能说明

本技能专为火山引擎Seedream 4.5模型设计，提供完整的图片生成功能：

- **文生图**：根据文字描述生成单张或多张图片
- **图生图**：基于参考图片进行风格转换或内容修改
- **多图生图**：结合多张参考图片生成新图片
- **批量生成**：一次请求生成多张图片（最多15张）
- **无水印生成**：支持生成不带水印的图片
- **多种输出格式**：支持PNG和JPEG格式

## 模型信息

- **模型名称**：`doubao-seedream-4-5-251128`
- **发布时间**：2025年11月
- **特点**：
  - 更强的细节表现能力
  - 更好的复杂场景处理
  - 更精准的风格还原
  - 平衡了质量和速度
  - 完美支持中文提示词

## 使用方法

### 基本使用（文生图）

```bash
python scripts/seedream_4_5.py -p "一只可爱的小猫在花园里玩耍"
```

### 指定尺寸

```bash
python scripts/seedream_4_5.py -p "美丽的日落" -s 2048x2048
```

### 生成多张图片

```bash
python scripts/seedream_4_5.py -p "生成3张可爱的小狗图片" -g --max-images 3
```

### 图生图（基于参考图片）

```bash
python scripts/seedream_4_5.py -p "把这张图片转换成动漫风格" -i "https://example.com/image.jpg"
```

### 无水印+PNG格式

```bash
python scripts/seedream_4_5.py -p "一张漂亮的风景画" --no-watermark --output-format png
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
| `--output-format` | - | 输出格式：`png` 或 `jpeg` | `jpeg` |
| `--timeout` | `-t` | 超时时间（秒） | `600` |
| `--no-watermark` | - | 禁用水印 | `false` |

## 图片尺寸说明

支持以下尺寸格式：

- **分辨率级别**：`1K`、`2K`、`4K`
- **精确尺寸**：如 `2048x2048`、`2384x1728`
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

# 可选：默认模型名称
export MODEL_IMAGE_NAME="doubao-seedream-4-5-251128"
```

## Python API使用

除了命令行，也可以在Python代码中直接调用：

```python
import asyncio
from seedream_4_5 import seedream_4_5_generate

async def main():
    # 文生图
    result = await seedream_4_5_generate([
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

### Seedream 4.5 相比 4.0 的优势

- **更强的细节表现**：在纹理、光影、材质等方面有更出色的表现
- **更好的复杂场景处理**：能够更好地处理包含多个元素和复杂构图的场景
- **更精准的风格还原**：对特定艺术风格的还原更加准确
- **平衡的质量和速度**：在保持高质量的同时，维持了合理的生成速度

## 常见问题

### Q: 生成的图片不符合预期怎么办？
A: 尝试调整提示词，添加更多细节描述，或调整图片尺寸。

### Q: 可以生成多少张图片？
A: 单次请求最多15张图片。如需更多，请分批请求。

### Q: 生成的URL有效期是多久？
A: URL格式的返回结果有效期为24小时，建议及时下载保存。

### Q: 支持哪些参考图片格式？
A: 支持常见的图片格式（JPG、PNG等），可以通过URL或Base64提供。

## 技术支持

如遇到问题，请检查：
1. API密钥是否正确配置
2. 网络连接是否正常
3. 提示词是否符合要求
4. 参考图片URL是否可访问

---

**注意**：使用本技能请遵守火山引擎的服务条款和相关法律法规。
