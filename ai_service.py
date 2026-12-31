import os
from typing import Callable, Optional


def get_api_key() -> Optional[str]:
    key = os.getenv("GROQ_API_KEY", "").strip()
    return key or None


def call_groq_ai(description: str, api_key: Optional[str] = None, model: str = "openai/gpt-oss-20b") -> str:
    key = api_key or get_api_key()
    if not key:
        raise RuntimeError("Missing GROQ_API_KEY")

    from groq import Groq

    client = Groq(api_key=key)
    prompt = (
        "你是宿舍報修分類助手。請只回覆一行，三個欄位用直線符號 | 隔開："
        "類別|緊急程度|棟別\n"
        "類別只能是：水電、網路、家具、其他、未知\n"
        "緊急程度只能是：高、中、低\n"
        "描述中有漏水、停電、跳電時，緊急程度一律為高。\n"
        "棟別只能是：A棟、B棟、C棟、未知\n"
        "範例：水電|中|A棟\n"
        f"報修內容：{description}"
    )
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    return (response.choices[0].message.content or "").strip()


def fake_ai(description: str) -> str:
    """測試與離線用的假 AI，回傳 類別|緊急程度|棟別 格式。"""
    building = "未知"
    for b in ("A棟", "B棟", "C棟"):
        if b in description:
            building = b
            break

    if any(k in description for k in ("漏水", "停電", "跳電")):
        urgency = "高"
    elif any(k in description for k in ("網路", "Wi-Fi", "wifi")):
        urgency = "低"
    else:
        urgency = "中"

    if any(k in description for k in ("水", "電", "燈", "漏水", "停電", "跳電")):
        category = "水電"
    elif any(k in description for k in ("網", "Wi-Fi", "wifi", "網路")):
        category = "網路"
    elif any(k in description for k in ("桌", "椅", "床", "櫃", "門")):
        category = "家具"
    else:
        category = "未知"

    return f"{category}|{urgency}|{building}"


def parse_ai_response(raw_text: str) -> dict[str, str]:
    first_line = raw_text.strip().splitlines()[0] if raw_text and raw_text.strip() else ""
    parts = [p.strip() for p in first_line.split("|")]
    if len(parts) != 3:
        return {"category": "未知", "urgency": "中", "building": "未知"}

    category, urgency, building = parts
    if category not in {"水電", "網路", "家具", "其他"}:
        category = "未知"
    if urgency not in {"高", "中", "低"}:
        urgency = "中"
    if building not in {"A棟", "B棟", "C棟"}:
        building = "未知"

    return {"category": category, "urgency": urgency, "building": building}


def classify_repair(
    description: str,
    ai_caller: Optional[Callable[[str], str]] = None,
    use_fake_ai: bool = False,
) -> dict[str, str]:
    caller = ai_caller or (fake_ai if use_fake_ai else call_groq_ai)
    raw = caller(description)
    return parse_ai_response(raw)