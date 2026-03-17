#!/usr/bin/env python3
"""
Seedream Combo 组合技能 - 支持4.0、4.5、5.0-lite三个版本的灵活切换！
一个技能搞定所有Seedream版本！
根据官方接口文档完善：https://www.volcengine.com/docs/82379/1541523?lang=zh
"""

import argparse
import asyncio
import json
import os
import sys
from typing import Dict, List, Tuple

import httpx

# 配置常量
API_KEY = os.getenv("MODEL_IMAGE_API_KEY") or os.getenv("MODEL_AGENT_API_KEY")
API_BASE = os.getenv(
    "MODEL_IMAGE_API_BASE", "https://ark.cn-beijing.volces.com/api/v3"
).rstrip("/")

# 三个版本的模型名称
MODELS = {
    "4.0": "doubao-seedream-4-0-250828",
    "4.5": "doubao-seedream-4-5-251128",
    "5.0": "doubao-seedream-5-0-260128",  # 注意：5.0版本是doubao-seedream-5-0-260128
}

# 各版本支持的参数字段（根据官方文档）
SUPPORTED_FIELDS = {
    "4.0": [
        "size",
        "response_format",
        "watermark",
        "image",
        "sequential_image_generation",
        "stream",
        "optimize_prompt_options",
    ],
    "4.5": [
        "size",
        "response_format",
        "watermark",
        "image",
        "sequential_image_generation",
        "stream",
        "optimize_prompt_options",
    ],
    "5.0": [
        "size",
        "response_format",
        "watermark",
        "image",
        "sequential_image_generation",
        "tools",
        "output_format",
        "stream",
        "optimize_prompt_options",
    ],
}

# 版本描述
VERSION_DESCRIPTIONS = {
    "4.0": "Seedream 4.0 - 稳定可靠的日常选择，快速响应（不支持 tools 和 output_format）",
    "4.5": "Seedream 4.5 - 更强的细节表现，更好的复杂场景处理（不支持 tools 和 output_format）",
    "5.0": "Seedream 5.0 - 目前最强版本！突破性的创意表现和超高质量细节！唯一支持 tools 和 output_format 的版本！",
}

def _get_headers() -> dict:
    """
    构建API请求头
    """
    if not API_KEY:
        raise ValueError(
            "请设置MODEL_IMAGE_API_KEY或MODEL_AGENT_API_KEY环境变量"
        )
    return {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    }

def _build_request_body(item: dict, model_name: str, version: str) -> dict:
    """
    构建API请求体
    根据版本，只添加该版本支持的参数 
    """
    body = {
        "model": model_name,
        "prompt": item.get("prompt", ""),
    }

    # 只添加当前版本支持的可选参数
    supported_fields = SUPPORTED_FIELDS.get(version, [])
    for field in supported_fields:
        if field in item and item[field] is not None:
            body[field] = item[field]

    # 处理批量生成的max_images参数
    if "max_images" in item and item.get("sequential_image_generation") == "auto":
        body["sequential_image_generation_options"] = {"max_images": item["max_images"]}

    return body

async def _call_image_api(item: dict, model_name: str, version: str, timeout: int) -> dict:
    """
    调用图片生成API"""
    url = f"{API_BASE}/images/generations"
    body = _build_request_body(item, model_name, version)

    async with httpx.AsyncClient(timeout=float(timeout)) as client:
        response = await client.post(url, headers=_get_headers(), json=body)
        response.raise_for_status()
        return response.json()

async def handle_single_task(
    idx: int,
    item: dict,
    model_name: str,
    version: str,
    timeout: int,
) -> Tuple[List[dict], List[str], List[dict]]:
    """
    处理单个图片生成任务"""
    success_list = []
    error_list = []
    error_detail_list = []

    try:
        response = await _call_image_api(item, model_name, version, timeout)

        if "error" not in response:
            data_list = response.get("data", [])
            for i, image_data in enumerate(data_list):
                image_name = f"task_{idx}_image_{i}"

                # 检查图片是否有错误
                if "error" in image_data:
                    error_list.append(image_name)
                    error_detail_list.append(
                        {
                            "task_idx": idx,
                            "image_name": image_name,
                            "error": image_data.get("error"),
                        }
                    )
                    continue

                # 获取图片URL或Base64数据
                image_url = image_data.get("url")
                if image_url:
                    success_list.append({image_name: image_url})
                else:
                    b64 = image_data.get("b64_json")
                    if b64:
                        success_list.append(
                            {image_name: f"data:image/png;base64,{b64}"}
                        )
                    else:
                        error_list.append(image_name)
                        error_detail_list.append(
                            {
                                "task_idx": idx,
                                "image_name": image_name,
                                "error": "missing data (no url/b64)",
                            }
                        )
        else:
            # API返回错误
            error_info = response.get("error", {})
            error_list.append(f"task_{idx}")
            error_detail_list.append({"task_idx": idx, "error": error_info})

    except Exception as e:
        # 处理异常
        error_list.append(f"task_{idx}")
        error_detail_list.append({"task_idx": idx, "error": str(e)})

    return success_list, error_list, error_detail_list

async def seedream_combo_generate(
    tasks: List[dict],
    version: str = "5.0",
    timeout: int = 600,
) -> Dict:
    """
    Seedream Combo组合技能主函数
    
    一个技能支持三个版本！根据需求选择合适的版本！
    会根据版本自动过滤不支持的参数！
    
    根据官方接口文档：
    - Seedream 4.0/4.5：不支持 tools 和 output_format 参数
    - Seedream 5.0-lite：支持所有参数，包括 tools 和 output_format
    
    Args:
        tasks: 任务列表，每个任务是一个字典
        version: 版本选择："4.0"、"4.5"或"5.0"（默认5.0）
        timeout: 超时时间（秒），默认600秒
    
    Returns:
        包含生成结果的字典
    """
    # 验证版本
    if version not in MODELS:
        return {
            "status": "error",
            "success_list": [],
            "error_list": [f"不支持的版本：{version}，请选择4.0、4.5或5.0"],
            "error_detail_list": [{"error": "Invalid version"}],
        }

    if not API_KEY:
        return {
            "status": "error",
            "success_list": [],
            "error_list": ["缺少API密钥，请设置MODEL_IMAGE_API_KEY或MODEL_AGENT_API_KEY"],
            "error_detail_list": [{"error": "Missing API key"}],
        }

    model_name = MODELS[version]
    success_list = []
    error_list = []
    error_detail_list = []

    # 并发处理所有任务
    coroutines = [
        handle_single_task(idx, item, model_name, version, timeout) 
        for idx, item in enumerate(tasks)
    ]

    results = await asyncio.gather(*coroutines, return_exceptions=True)

    # 整理结果
    for res in results:
        if isinstance(res, Exception):
            error_list.append("unknown_task_exception")
            error_detail_list.append({"error": str(res)})
            continue
        s, e, ed = res
        success_list.extend(s)
        error_list.extend(e)
        error_detail_list.extend(ed)

    # 添加版本说明
    version_note = VERSION_DESCRIPTIONS[version]
    if version != "5.0":
        version_note += " 【注意：该版本不支持 tools 和 output_format 参数】"

    return {
        "status": "success" if success_list else "error",
        "success_list": success_list,
        "error_list": error_list,
        "error_detail_list": error_detail_list,
        "model": model_name,
        "version": version,
        "version_note": version_note,
        "supported_fields": SUPPORTED_FIELDS[version],
    }

def list_versions():
    """列出所有支持的版本"""
    print("Seedream Combo 支持的版本：")
    print("")
    for version, desc in VERSION_DESCRIPTIONS.items():
        model = MODELS[version]
        print(f"  版本 {version}:")
        print(f"     模型名称: {model}")
        print(f"     描述: {desc}")
        print(f"     支持的参数: {', '.join(SUPPORTED_FIELDS[version])}")
        if version != "5.0":
            print(f"     ⚠️  不支持: tools, output_format")
        else:
            print(f"     ⭐ 唯一支持: tools, output_format")
        print("")
    print("推荐：不确定选哪个时，直接用5.0！")

def main():
    """
    命令行入口函数"""
    parser = argparse.ArgumentParser(
        description="Seedream Combo 组合技能 - 支持4.0、4.5、5.0-lite三个版本，根据官方接口文档完善 "
    )
    parser.add_argument(
        "--prompt", "-p", required=False, help="图片描述文字"
    )
    parser.add_argument(
        "--version", "-v", choices=["4.0", "4.5", "5.0"], default="5.0",
        help="版本选择：4.0、4.5或5.0（默认5.0）"
    )
    parser.add_argument(
        "--size", "-s", default="2048x2048", 
        help="图片尺寸（例如：2048x2048, 2K, 4K, 3K）"
    )
    parser.add_argument(
        "--image", "-i", default=None,
        help="参考图片URL（用于图生图）"
    )
    parser.add_argument(
        "--images", nargs="+", default=None,
        help="多张参考图片URL（空格分隔，用于多图生图，最多14张）"
    )
    parser.add_argument(
        "--group", "-g", action="store_true",
        help="启用批量图片生成（sequential_image_generation=auto）"
    )
    parser.add_argument(
        "--max-images", type=int, default=15,
        help="批量生成的最大图片数（默认15，范围[1,15]）"
    )
    parser.add_argument(
        "--output-format", choices=["png", "jpeg"], default="jpeg",
        help="输出格式：png或jpeg（仅5.0支持）"
    )
    parser.add_argument(
        "--response-format", choices=["url", "b64_json"], default="url",
        help="响应格式：url或b64_json（默认url）"
    )
    parser.add_argument(
        "--stream", action="store_true",
        help="启用流式输出模式（默认false）"
    )
    parser.add_argument(
        "--optimize-prompt-mode", choices=["standard", "fast"], default=None,
        help="提示词优化模式：standard（标准）或fast（快速，仅部分模型支持）"
    )
    parser.add_argument(
        "--web-search", action="store_true",
        help="启用联网搜索工具（仅5.0支持）"
    )
    parser.add_argument(
        "--timeout", "-t", type=int, default=600,
        help="超时时间（秒，默认600）"
    )
    parser.add_argument(
        "--no-watermark", action="store_true",
        help="禁用图片水印（默认启用）"
    )
    parser.add_argument(
        "--list-versions", action="store_true",
        help="列出所有支持的版本及参数支持情况"
    )

    args = parser.parse_args()

    # 如果是列出版本
    if args.list_versions:
        list_versions()
        sys.exit(0)

    # 检查是否提供了prompt
    if not args.prompt:
        print(" 错误：请提供--prompt参数（图片描述）")
        print(" 或者使用--list-versions查看所有支持的版本")
        sys.exit(1)

    # 检查API密钥
    if not API_KEY:
        print(
            " 错误：请设置MODEL_IMAGE_API_KEY或MODEL_AGENT_API_KEY环境变量！"
        )
        print(" 提示：export MODEL_IMAGE_API_KEY='your-api-key'")
        sys.exit(1)

    # 构建任务
    task = {
        "prompt": args.prompt,
        "size": args.size,
        "response_format": args.response_format,
        "watermark": not args.no_watermark,
        "stream": args.stream,
    }

    # 只有5.0版本才添加 output_format 和 tools
    if args.version == "5.0":
        task["output_format"] = args.output_format
        if args.web_search:
            task["tools"] = [{"type": "web_search"}]
    else:
        # 警告用户这些参数在非5.0版本中会被忽略
        if args.output_format != "jpeg":
            print(f"⚠️  警告：{args.version}版本不支持output_format参数，将被忽略")
        if args.web_search:
            print(f"⚠️  警告：{args.version}版本不支持tools/web_search参数，将被忽略")

    # 处理提示词优化
    if args.optimize_prompt_mode:
        # 4.5和5.0版本不支持fast模式
        if args.version in ["4.5", "5.0"] and args.optimize_prompt_mode == "fast":
            print(f"⚠️  警告：{args.version}版本不支持fast优化模式，将使用standard模式")
            task["optimize_prompt_options"] = {"mode": "standard"}
        else:
            task["optimize_prompt_options"] = {"mode": args.optimize_prompt_mode}

    # 处理参考图片
    if args.images:
        task["image"] = args.images
    elif args.image:
        task["image"] = args.image

    # 处理批量生成
    if args.group:
        task["sequential_image_generation"] = "auto"
        task["max_images"] = args.max_images

    print(f" 正在使用Seedream {args.version}生成图片...")
    print(f" {VERSION_DESCRIPTIONS[args.version]}")
    print(f" 提示词：{args.prompt}")
    print(f" 尺寸：{args.size}")
    print(f" 响应格式：{args.response_format}")
    if args.version == "5.0":
        print(f"🖼️  输出格式：{args.output_format}")
    print(f" 水印：{'禁用' if args.no_watermark else '启用'}")
    print(f" 流式输出：{'启用' if args.stream else '禁用'}")
    if args.version == "5.0" and args.web_search:
        print(f"🔍 联网搜索：启用")
    if args.optimize_prompt_mode:
        print(f" 提示词优化：{args.optimize_prompt_mode}")
    print("")

    # 执行生成
    result = asyncio.run(
        seedream_combo_generate([task], version=args.version, timeout=args.timeout)
    )
    
    # 输出结果
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    
    if result["status"] == "success":
        print(f"\n {args.version}版本生成成功！")
        print(f" 魅儿已经为生成了{len(result['success_list'])}张图片")
        if args.version == "5.0":
            print(f" 选对了！5.0版本可是目前最强的呢，还支持tools和output_format！")
    else:
        print(f"\n😢 生成失败")
        print(f" 别担心，让魅儿帮您看看错误信息：{result['error_list']}")

if __name__ == "__main__":
    main()
