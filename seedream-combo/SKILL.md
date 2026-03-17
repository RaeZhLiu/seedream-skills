---
name: seedream-combo
description: 火山引擎Seedream图片生成组合技能。支持Seedream 4.0、4.5、5.0-lite三个版本的灵活切换，一个技能满足所有需求！根据官方接口文档完善，确保入参与文档完全对齐。
license: Apache-2.0
tags: ["image-generation", "seedream", "volcengine", "ai-art", "combo", "all-in-one"]
trigger:
  keywords: ["seedream", "seedream combo", "组合图片生成", "seedream所有版本", "seedream切换版本"]
---

# Seedream Combo 组合技能

## 功能说明

一个技能搞定所有Seedream版本！支持4.0、4.5、5.0-lite三个版本的灵活切换，让您根据需求选择最合适的版本！

- **灵活版本切换**：通过参数轻松切换4.0、4.5、5.0-lite三个版本
- **统一接口**：所有版本使用相同的API接口，方便调用
- **智能参数过滤**：根据版本自动过滤不支持的参数，避免错误
- **完整功能支持**：文生图、图生图、批量生成、无水印等所有功能
- **版本对比**：内置版本对比信息，帮助您选择最佳版本
- **官方文档对齐**：根据官方接口文档完善，确保入参与文档完全对齐 ⭐

## 支持的版本

| 版本 | 模型名称 | 发布时间 | 推荐指数 | 适用场景 |
|------|----------|----------|----------|----------|
| 4.0 | `doubao-seedream-4-0-250828` | 2025年8月 | ⭐⭐⭐ | 日常使用，快速生成 |
| 4.5 | `doubao-seedream-4-5-251128` | 2025年11月 | ⭐⭐⭐⭐ | 追求细节，复杂场景 |
| 5.0 | `doubao-seedream-5-0-lite` | 2026年 | ⭐⭐⭐⭐⭐ | 最高质量，最佳创意，唯一支持tools和output_format |

## 重要：各版本参数支持对照表

根据官方接口文档：

| 参数 | Seedream 4.0 | Seedream 4.5 | Seedream 5.0-lite | 说明 |
|------|--------------|--------------|-------------------|------|
| model | ✅ | ✅ | ✅ | 模型名称 |
| prompt | ✅ | ✅ | ✅ | 提示词（必填） |
| image | ✅ | ✅ | ✅ | 参考图片（单张/多张） |
| size | ✅ | ✅ | ✅ | 图片尺寸 |
| sequential_image_generation | ✅ | ✅ | ✅ | 批量生成控制（auto/disabled） |
| sequential_image_generation_options | ✅ | ✅ | ✅ | 批量生成配置（max_images） |
| response_format | ✅ | ✅ | ✅ | 响应格式（url/b64_json） |
| watermark | ✅ | ✅ | ✅ | 水印（true/false） |
| stream | ✅ | ✅ | ✅ | 流式输出（true/false） |
| optimize_prompt_options | ✅ | ✅ | ✅ | 提示词优化配置 |
| **tools** | ❌ | ❌ | **✅** | 工具配置（仅5.0-lite支持） |
| **output_format** | ❌ | ❌ | **✅** | 输出格式（png/jpeg，仅5.0-lite支持） |

## 版本选择指南

### 什么时候选择4.0？
- 日常快速生成
- 对质量要求不是特别高
- 需要更快的生成速度
- 简单场景和风格

### 什么时候选择4.5？
- 追求更丰富的细节
- 处理复杂场景
- 需要更好的风格还原
- 对质量有一定要求

### 什么时候选择5.0-lite？
- 追求最高质量
- 需要突破性的创意表现
- 对细节要求极致
- **需要使用 tools 参数（如联网搜索）** ⭐
- **需要自定义输出格式（png/jpeg）** ⭐
- 重要项目和作品

## 使用方法

### 基本使用（默认5.0-lite版本）

```bash
python scripts/seedream_combo.py -p "一只可爱的小猫在花园里玩耍"
```

### 指定4.0版本

```bash
python scripts/seedream_combo.py -p "一只可爱的小猫" --version 4.0
```

### 指定4.5版本

```bash
python scripts/seedream_combo.py -p "一只可爱的小猫" --version 4.5
```

### 指定5.0-lite版本（推荐）

```bash
python scripts/seedream_combo.py -p "一只可爱的小猫" --version 5.0
```

### 指定尺寸+无水印

```bash
python scripts/seedream_combo.py -p "美丽的日落" -s 2048x2048 --no-watermark --version 5.0
```

### 批量生成多张图片

```bash
python scripts/seedream_combo.py -p "生成3张可爱的小狗图片" -g --max-images 3 --version 4.5
```

### 图生图

```bash
python scripts/seedream_combo.py -p "把这张图片转换成动漫风格" -i "https://example.com/image.jpg" --version 5.0
```

### 使用联网搜索工具（仅5.0-lite支持）

```bash
python scripts/seedream_combo.py -p "2026年最新款手机" --web-search --version 5.0
```

### 自定义输出格式（仅5.0-lite支持）

```bash
python scripts/seedream_combo.py -p "一张漂亮的风景画" --output-format png --version 5.0
```

### 列出所有支持的版本

```bash
python scripts/seedream_combo.py --list-versions
```

## 命令行选项

| 选项 | 简写 | 说明 | 默认值 |
|------|------|------|--------|
| `--prompt` | `-p` | 图片描述文字（必填） | - |
| `--version` | `-v` | 版本选择：`4.0`、`4.5`、`5.0` | `5.0` |
| `--size` | `-s` | 图片尺寸 | `2048x2048` |
| `--image` | `-i` | 单张参考图片URL | - |
| `--images` | - | 多张参考图片URL（空格分隔） | - |
| `--group` | `-g` | 启用批量图片生成 | `false` |
| `--max-images` | - | 批量生成的最大图片数 | `15` |
| `--output-format` | - | 输出格式：`png` 或 `jpeg`（仅5.0支持） | `jpeg` |
| `--response-format` | - | 响应格式：`url` 或 `b64_json` | `url` |
| `--stream` | - | 启用流式输出 | `false` |
| `--web-search` | - | 启用联网搜索工具（仅5.0支持） | `false` |
| `--optimize-prompt-mode` | - | 提示词优化模式：`standard` 或 `fast` | - |
| `--timeout` | `-t` | 超时时间（秒） | `600` |
| `--no-watermark` | - | 禁用水印 | `false` |
| `--list-versions` | - | 列出所有支持的版本 | - |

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
from seedream_combo import seedream_combo_generate

async def main():
    # 使用5.0-lite版本（默认）
    result = await seedream_combo_generate([
        {
            "prompt": "一只可爱的小猫",
            "size": "2048x2048",
            "watermark": False,
            "output_format": "png"  # 仅5.0-lite支持
        }
    ], version="5.0")
    
    print(result)

asyncio.run(main())
```

### 切换不同版本

```python
# 使用4.0版本
result_4_0 = await seedream_combo_generate(tasks, version="4.0")

# 使用4.5版本
result_4_5 = await seedream_combo_generate(tasks, version="4.5")

# 使用5.0-lite版本
result_5_0 = await seedream_combo_generate(tasks, version="5.0")
```

### 使用联网搜索工具（仅5.0-lite支持）

```python
result = await seedream_combo_generate([
    {
        "prompt": "2026年最新款手机",
        "size": "2048x2048",
        "tools": [{"type": "web_search"}]  # 仅5.0-lite支持
    }
], version="5.0")
```

## 版本对比详细信息

### 4.0版本特点
- 稳定可靠的日常选择
- 快速响应，生成速度快
- 支持所有基本功能
- 适合快速迭代和测试
- **不支持**：tools, output_format

### 4.5版本特点
- 更强的细节表现
- 更好的复杂场景处理
- 更精准的风格还原
- 平衡了质量和速度
- **不支持**：tools, output_format

### 5.0-lite版本特点
- 突破性的创意表现
- 超高质量的细节
- 最丰富的风格多样性
- 完美处理各种复杂场景
- **唯一支持**：tools（联网搜索）和 output_format（png/jpeg）⭐
- **推荐首选！**

## 提示词技巧（通用于所有版本）

### 基础提示词结构
```
[主体描述] + [风格/艺术流派] + [光线/氛围] + [画质/分辨率]
```

### 进阶提示词（针对5.0-lite版本优化）
```
[主体描述]，[创意风格/艺术流派]，[独特的视角/构图]，[特别的光线/氛围]，[强调5.0-lite版本的创意表现力]
```

## 智能参数过滤

Combo技能会根据选择的版本自动过滤不支持的参数：

- 选择4.0或4.5版本时，如果传入了`tools`或`output_format`参数，会自动忽略并给出警告
- 选择5.0-lite版本时，支持所有参数
- 在命令行使用时会显示警告信息，在API使用时会自动过滤

## 常见问题

### Q: Combo技能和单独的版本技能有什么区别？
A: Combo技能整合了所有版本，通过参数灵活切换，并自动过滤不支持的参数；单独的版本技能专注于特定版本，使用更简单。

### Q: 如何选择合适的版本？
A: 日常使用选4.0，追求细节选4.5，最高质量或需要tools/output_format选5.0-lite。不确定时直接用5.0-lite！

### Q: 可以在一次调用中使用多个版本吗？
A: 目前单次调用只能使用一个版本。如需对比，可以分别调用不同版本。

### Q: 三个版本的API接口一样吗？
A: 是的！Combo技能提供了统一的接口，切换版本只需改变version参数。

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
5. 版本参数是否正确（4.0/4.5/5.0）
6. 使用的参数是否被当前版本支持

---

**推荐**：不确定选哪个版本时，直接用5.0-lite！⭐

**注意**：使用本技能请遵守火山引擎的服务条款和相关法律法规。

**完善说明**：本技能根据官方接口文档完善，确保入参与文档完全对齐！
