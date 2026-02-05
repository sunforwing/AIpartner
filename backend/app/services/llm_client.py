import os
import json
import asyncio
import logging
from typing import List, Dict, Optional
import aiohttp

logger = logging.getLogger(__name__)


def _get_env(name: str, default: Optional[str] = None) -> Optional[str]:
    value = os.getenv(name)
    return value if value else default


async def call_llm(messages: List[Dict[str, str]], max_tokens: int = 1024, temperature: float = 0.6) -> str:
    """调用兼容 OpenAI 的 Chat Completions 接口并返回回复内容。"""

    # api_key = _get_env("LLM_API_KEY","89nmVj0GRh3MXVZVLXvfuQyhBaZrPWH/TWMYcw8LVhM=")
    # base_url = _get_env(
    #     "LLM_BASE_URL",
    #     "https://pjbd5cjc9cbmcqkam55hdbpjmcja88gk.openapi.ai4s.com.cn",
    # )
    # model = _get_env("LLM_MODEL")
    api_key = "sk-cZLHpvImspQFPh9iA2z4bw"
    base_url = " https://www.litellm.org"
    model = "gemini/gemini-3-pro-preview"
    
    timeout_sec = int(_get_env("LLM_TIMEOUT", "60"))

    if not api_key:
        raise RuntimeError("Missing LLM_API_KEY environment variable")

    if base_url.rstrip("/").endswith("/v1/chat/completions"):
        url = base_url.rstrip("/")
    else:
        url = base_url.rstrip("/") + "/v1/chat/completions"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }

    payload = {
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "stream": False,
    }
    if model:
        payload["model"] = model

    timeout = aiohttp.ClientTimeout(total=timeout_sec)

    connector = aiohttp.TCPConnector(ssl=False)
    async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
        async with session.post(url, headers=headers, json=payload) as response:
            text = await response.text()
            if response.status >= 400:
                logger.error("LLM HTTP %s: %s", response.status, text[:500])
                raise RuntimeError(f"LLM HTTP error: {response.status}")

            try:
                data = json.loads(text)
                return data["choices"][0]["message"]["content"].strip()
            except (KeyError, IndexError, json.JSONDecodeError) as exc:
                logger.error("LLM response parse error: %s", exc)
                raise RuntimeError("LLM response parse error") from exc


def call_llm_sync(messages: List[Dict[str, str]], max_tokens: int = 1024, temperature: float = 0.6) -> str:
    """同步包装，供 Flask 路由调用。"""
    return asyncio.run(call_llm(messages, max_tokens=max_tokens, temperature=temperature))
