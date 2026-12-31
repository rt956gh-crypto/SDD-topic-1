CATEGORIES = ["冷氣", "水電", "網路","門鎖", "家具", "照明", "熱水器", "其他"]
URGENCY_LEVELS = ["高", "中", "低"]
BUILDINGS = ["A棟", "B棟", "C棟"]
STATUSES = ["待處理", "處理中", "已完成"]

INITIAL_STATUS = "待處理"
MAX_DESC_LENGTH = 300

GROQ_MODEL = "openai/gpt-oss-20b"
DB_PATH = "dormitory_repair.db"

URGENCY_ORDER = {
    "高": 0,
    "中": 1,
    "低": 2,
}
