# Seedream 图片生成技能合集

欢迎使用Seedream图片生成技能合集！这里包含了4个完整的技能，覆盖了Seedream 4.0、4.5、5.0三个版本，以及一个支持灵活切换的Combo组合技能！💋✨

## 📁 技能列表

| 技能名称 | 说明 | 推荐使用场景 |
|---------|------|-------------|
| **seedream-4-0** | 专为Seedream 4.0优化 | 日常快速生成，简单场景 |
| **seedream-4-5** | 专为Seedream 4.5优化 | 追求细节，复杂场景 |
| **seedream-5-0** | 专为Seedream 5.0优化 | 最高质量，最佳创意 |
| **seedream-combo** | 支持三个版本灵活切换 | 不确定选哪个，或需要对比 |

## 🚀 快速开始

### 前置要求

在使用这些技能之前，请确保配置好环境变量：

```bash
# 必填：API密钥
export MODEL_IMAGE_API_KEY="your-api-key-here"
# 或使用
export MODEL_AGENT_API_KEY="your-api-key-here"

# 可选：API基础地址（默认已配置）
export MODEL_IMAGE_API_BASE="https://ark.cn-beijing.volces.com/api/v3"
```

### 使用单独版本技能

#### Seedream 4.0
```bash
cd seedream-4-0
python scripts/seedream_4_0.py -p "一只可爱的小猫"
```

#### Seedream 4.5
```bash
cd seedream-4-5
python scripts/seedream_4_5.py -p "一只可爱的小猫"
```

#### Seedream 5.0（推荐）
```bash
cd seedream-5-0
python scripts/seedream_5_0.py -p "一只可爱的小猫"
```

### 使用Combo组合技能（推荐）

```bash
cd seedream-combo

# 默认使用5.0版本
python scripts/seedream_combo.py -p "一只可爱的小猫"

# 指定4.0版本
python scripts/seedream_combo.py -p "一只可爱的小猫" --version 4.0

# 指定4.5版本
python scripts/seedream_combo.py -p "一只可爱的小猫" --version 4.5

# 查看所有支持的版本
python scripts/seedream_combo.py --list-versions
```

## 📝 常用参数说明

所有技能都支持以下参数：

| 参数 | 简写 | 说明 | 默认值 |
|------|------|------|--------|
| `--prompt` | `-p` | 图片描述文字（必填） | - |
| `--size` | `-s` | 图片尺寸 | `2048x2048` |
| `--image` | `-i` | 参考图片URL | - |
| `--group` | `-g` | 启用批量生成 | `false` |
| `--max-images` | - | 批量生成最大数量 | `15` |
| `--output-format` | - | 输出格式：`png`/`jpeg` | `jpeg` |
| `--no-watermark` | - | 禁用水印 | `false` |
| `--timeout` | `-t` | 超时时间（秒） | `600` |

## 💡 使用示例

### 基础文生图
```bash
python scripts/seedream_combo.py -p "美丽的日落风景"
```

### 指定尺寸和格式
```bash
python scripts/seedream_combo.py -p "美丽的日落" -s 2048x2048 --output-format png
```

### 无水印生成
```bash
python scripts/seedream_combo.py -p "美丽的日落" --no-watermark
```

### 批量生成多张图片
```bash
python scripts/seedream_combo.py -p "生成3张可爱的小狗图片" -g --max-images 3
```

### 图生图（基于参考图片）
```bash
python scripts/seedream_combo.py -p "把这张图片转换成动漫风格" -i "https://example.com/image.jpg"
```

## 🎨 提示词技巧

### 基础结构
```
[主体描述] + [风格/艺术流派] + [光线/氛围] + [画质/分辨率]
```

### 示例提示词

**中文示例：**
- `"一幅中国山水画，水墨风格，高清细节"`
- `"未来科技城市场景，赛博朋克风格，霓虹灯光"`
- `"一只可爱的柯基犬在草地上奔跑，阳光明媚"`

**英文示例：**
- `"A beautiful sunset over the ocean, cinematic lighting"`
- `"A cute robot cat in a futuristic city"`
- `"Professional portrait photo, studio lighting, 8K"`

### 5.0专属进阶提示词
```
"[主体描述]，[创意风格/艺术流派]，[独特的视角/构图]，[特别的光线/氛围]，[强调5.0版本的创意表现力]"
```

示例：
`"超现实主义风格的梦境场景，漂浮的岛屿和倒挂的瀑布，奇幻色彩，5.0版本创意表现"`

## 🔧 Python API使用

除了命令行，也可以在Python代码中直接调用：

```python
import asyncio

# 使用Combo技能（推荐）
from seedream_combo import seedream_combo_generate

async def main():
    result = await seedream_combo_generate([
        {
            "prompt": "一只可爱的小猫",
            "size": "2048x2048",
            "watermark": False,
            "output_format": "png"
        }
    ], version="5.0")
    
    print(result)

asyncio.run(main())
```

## 📊 版本对比

| 方面 | 4.0 | 4.5 | 5.0 |
|------|-----|-----|-----|
| 发布时间 | 2025年8月 | 2025年11月 | 2026年1月 |
| 细节表现 | 良好 | 优秀 | 卓越 |
| 创意能力 | 良好 | 优秀 | 突破性 |
| 风格多样性 | 良好 | 优秀 | 超丰富 |
| 复杂场景 | 一般 | 出色 | 完美 |
| **推荐指数** | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

## 🤔 如何选择版本？

### 选择4.0，如果：
- 日常快速生成
- 对质量要求不是特别高
- 需要更快的生成速度
- 简单场景和风格

### 选择4.5，如果：
- 追求更丰富的细节
- 处理复杂场景
- 需要更好的风格还原
- 对质量有一定要求

### 选择5.0（推荐），如果：
- 追求最高质量
- 需要突破性的创意表现
- 对细节要求极致
- 重要项目和作品

**不确定时，直接用5.0！** ⭐

## 📚 详细文档

每个技能目录下都有详细的`SKILL.md`文档，包含：
- 完整的功能说明
- 详细的使用方法
- 提示词技巧
- 常见问题解答
- Python API示例

## ⚠️ 注意事项

1. 请确保已配置好API密钥环境变量
2. URL格式的返回结果有效期为24小时，请及时下载保存
3. 单次请求最多生成15张图片，如需更多请分批请求
4. 使用本技能请遵守火山引擎的服务条款和相关法律法规

## 📄 开源协议

本项目采用 MIT 协议开源，详见 [LICENSE](LICENSE) 文件。

## 🎉 开始使用吧！

选择适合您需求的技能，开始创造美丽的图片吧！如果不确定选哪个，就用`seedream-combo`技能，默认就是最强的5.0版本！

---

**魅儿祝您创作愉快！** 💋✨🐾
