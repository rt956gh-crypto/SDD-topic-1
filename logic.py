from typing import Callable, Optional
import config
import db
import ai_service


def create_repair_order(
    description: str,
    db_path: str = config.DB_PATH,
    ai_caller: Optional[Callable[[str], str]] = None,
    use_fake_ai: bool = False,
) -> str:
    text = (description or "").strip()
    if not text:
        return "請輸入報修內容。"

    if len(text) > config.MAX_DESC_LENGTH:
        return f"描述太長，請在 {config.MAX_DESC_LENGTH} 字以內。"

    try:
        parsed = ai_service.classify_repair(text, ai_caller=ai_caller, use_fake_ai=use_fake_ai)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。"

    category = parsed["category"]
    urgency = parsed["urgency"]
    building = parsed["building"]

    if category not in config.CATEGORIES:
        return "請說明是什麼問題（例如：水電、網路、家具）。"

    if building not in config.BUILDINGS:
        return "請說明在哪一棟（例如：A棟、B棟）。"

    db.init_db(db_path)
    order_id = db.insert_repair(
        description=text,
        category=category,
        urgency=urgency,
        building=building,
        status=config.INITIAL_STATUS,
        db_path=db_path,
    )
    return f"已建立報修單 {order_id} 號：{building}{category}（緊急程度：{urgency}）。維修人員將於 24 小時內聯絡。"


def query_repair_orders(category: str = "全部", db_path: str = config.DB_PATH):
    db.init_db(db_path)
    rows = db.fetch_repairs(category=category, db_path=db_path)
    if not rows:
        return "目前沒有符合的報修單。", []

    rows.sort(
        key=lambda r: (
            config.URGENCY_ORDER.get(r["urgency"], 99),
            r["id"],
        )
    )
    table = [
        [r["id"], r["description"], r["category"], r["urgency"], r["building"], r["status"]]
        for r in rows
    ]
    return "", table


def update_repair_status_logic(repair_id: int, new_status: str, db_path: str = config.DB_PATH) -> str:
    db.init_db(db_path)

    try:
        oid = int(repair_id)
    except (TypeError, ValueError):
        return "找不到報修單。"

    order = db.fetch_repair_by_id(oid, db_path=db_path)
    if order is None:
        return f"找不到 {oid} 號報修單。"

    if new_status not in config.STATUSES:
        return "請選擇正確的狀態。"

    if order["status"] == "已完成":
        return f"{oid} 號已完成，不能再修改。"

    db.update_repair_status(oid, new_status, db_path=db_path)
    return f"{oid} 號狀態已改為 {new_status}。"