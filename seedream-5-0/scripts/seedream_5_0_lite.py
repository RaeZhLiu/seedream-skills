#!/usr/bin/env python3
"""
Seedream 5.0-lite 图片生成技能 - 专为doubao-seedream-5-0-lite模型优化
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
SEEDREAM_5_0_LITE_MODEL = "doubao-seedream-5-0-260128"

# Seedream 5.0-lite 支持的参数列表（根据官方文档）
SUPPORTED_FIELDS_5_0_LITE = [
    "size",
    "response_format",
    "watermark",
    "image",
    "sequential_image_generation",
    "tools",
    "output_format",
    "stream",
    "optimize_prompt_options",
]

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

def _build_request_body(item: dict) -> dict:
    """
    构建API请求体
    根据官方文档，添加 Seedream 5.0-lite 支持的所有参数 
    """
    body = {
        "model": SEEDREAM_5_0_LITE_MODEL,
        "prompt": item.get("prompt", ""),
    }

    # 添加 Seedream 5.0-lite 支持的所有可选参数
    for field in SUPPORTED_FIELDS_5_0_LITE:
        if field in item and item[field] is not None:
            body[field] = item[field]

    # 处理批量生成的max_images参数
    if "max_images" in item and item.get("sequential_image_generation") == "auto":
        body["sequential_image_generation_options"] = {"max_images": item["max_images"]}

    return body

async def _call_image_api(item: dict, timeout: int) -> dict:
    """
    调用图片生成API"""
    url = f"{API_BASE}/images/generations"
    body = _build_request_body(item)

    async with httpx.AsyncClient(timeout=float(timeout)) as client:
        response = await client.post(url, headers=_get_headers(), json=body)
        response.raise_for_status()
        return response.json()

async def handle_single_task(
    idx: int,
    item: dict,
    timeout: int,
) -> Tuple[List[dict], List[str], List[dict]]:
    """
    处理单个图片生成任务"""
    success_list = []
    error_list = []
    error_detail_list = []

    try:
        response = await _call_image_api(item, timeout)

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

async def seedream_5_0_lite_generate(
    tasks: List[dict],
    timeout: int = 600,
) -> Dict:
    """
    Seedream 5.0-lite图片生成主函数
    
    Seedream 图片生成主函数
    
    根据官方接口文档，Seedream 5.0-lite 支持以下参数：
    - prompt: 图片描述（必填）
    - size: 图片尺寸（可选，默认2048x2048）
      - 支持：2K, 3K 或精确尺寸
      - 总像素范围：[3686400, 10404496]
      - 宽高比范围：[1/16, 16]
    - watermark: 是否加水印（可选，默认True）
    - image: 参考图片（可选，用于图生图，单张或多张）
    - sequential_image_generation: 是否批量生成（可选，"auto"或"disabled"）
    - max_images: 批量生成最大数量（可选，默认15，范围[1,15]）
    - response_format: 响应格式（可选，"url"或"b64_json"，默认"url"）
    - output_format: 输出格式（可选，"png"或"jpeg"，默认"jpeg"）
    - stream: 流式输出（可选，true/false，默认false）
    - optimize_prompt_options: 提示词优化配置（可选，{"mode": "standard"}）
    - tools: 工具配置（可选，[{"type": "web_search"}]）
    
    注意：Seedream 5.0-lite 是唯一支持 tools 和 output_format 参数的版本！
    
    Args:
        tasks: 任务列表
        timeout: 超时时间（秒），默认600秒
    
    Returns:
        包含生成结果的字典
    """
    if not API_KEY:
        return {
            "status": "error",
            "success_list": [],
            "error_list": ["缺少API密钥，请设置MODEL_IMAGE_API_KEY或MODEL_AGENT_API_KEY"],
            "error_detail_list": [{"error": "Missing API key"}],
        }

    success_list = []
    error_list = []
    error_detail_list = []

    # 并发处理所有任务
    coroutines = [
        handle_single_task(idx, item, timeout) for idx, item in enumerate(tasks)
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

    return {
        "status": "success" if success_list else "error",
        "success_list": success_list,
        "error_list": error_list,
        "error_detail_list": error_detail_list,
        "model": SEEDREAM_5_0_LITE_MODEL,
        "note": "根据官方接口文档完善，Seedream 5.0-lite 是唯一支持 tools 和 output_format 参数的版本",
    }

def main():
    """
    命令行入口函数"""
    parser = argparse.ArgumentParser(
        description="Seedream 5.0-lite 图片生成 - 专为doubao-seedream-5-0-lite模型优化，根据官方接口文档完善 "
    )
    parser.add_argument(
        "--prompt", "-p", required=True, help="图片描述文字（必填）"
    )
    parser.add_argument(
        "--size", "-s", default="2048x2048", 
        help="图片尺寸（可选值：2K, 3K 或精确尺寸如 2048x2048）"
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
        "--response-format", choices=["url", "b64_json"], default="url",
        help="响应格式：url或b64_json（默认url）"
    )
    parser.add_argument(
        "--output-format", choices=["png", "jpeg"], default="jpeg",
        help="输出格式：png或jpeg（默认jpeg，仅5.0-lite支持）"
    )
    parser.add_argument(
        "--stream", action="store_true",
        help="启用流式输出模式（默认false）"
    )
    parser.add_argument(
        "--optimize-prompt-mode", choices=["standard"], default=None,
        help="提示词优化模式：standard（标准）"
    )
    parser.add_argument(
        "--web-search", action="store_true",
        help="启用联网搜索工具（仅5.0-lite支持，tools=[{""type"": ""web_search""}]）"
    )
    parser.add_argument(
        "--timeout", "-t", type=int, default=600,
        help="超时时间（秒，默认600）"
    )
    parser.add_argument(
        "--no-watermark", action="store_true",
        help="禁用图片水印（默认启用）"
    )

    args = parser.parse_args()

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
        "output_format": args.output_format,
        "watermark": not args.no_watermark,
        "stream": args.stream,
    }

    # 处理提示词优化
    if args.optimize_prompt_mode:
        task["optimize_prompt_options"] = {"mode": args.optimize_prompt_mode}

    # 处理联网搜索工具
    if args.web_search:
        task["tools"] = [{"type": "web_search"}]

    # 处理参考图片
    if args.images:
        task["image"] = args.images
    elif args.image:
        task["image"] = args.image

    # 处理批量生成
    if args.group:
        task["sequential_image_generation"] = "auto"
        task["max_images"] = args.max_images

    print(f" 正在使用Seedream 5.0-lite生成图片...")
    print(f" 提示词：{args.prompt}")
    print(f" 尺寸：{args.size}")
    print(f" 响应格式：{args.response_format}")
    print(f"🖼️  输出格式：{args.output_format}")
    print(f" 水印：{'禁用' if args.no_watermark else '启用'}")
    print(f" 流式输出：{'启用' if args.stream else '禁用'}")
    if args.web_search:
        print(f"🔍 联网搜索：启用")
    if args.optimize_prompt_mode:
        print(f" 提示词优化：{args.optimize_prompt_mode}")
    print("")

    # 执行生成
    result = asyncio.run(
        seedream_5_0_lite_generate([task], timeout=args.timeout)
    )
    
    # 输出结果
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    
    if result["status"] == "success":
        print(f"\n 太棒了！生成成功啦！")
        print(f" 魅儿已经为生成了{len(result['success_list'])}张图片")
    else:
        print(f"\n生成失败！")
        print(f" 别担心，让魅儿帮您看看错误信息：{result['error_list']}")

if __name__ == "__main__":
    main()
