import unittest
import config
import logic


class TestRepairSystem(unittest.TestCase):
    def test_config_categories(self):
        """測試報修類別設定是否正確（包含新增的冷氣）"""
        self.assertIn("冷氣", config.CATEGORIES)
        self.assertIn("水電", config.CATEGORIES)
        self.assertIn("網路", config.CATEGORIES)
        self.assertIn("家具", config.CATEGORIES)
        self.assertIn("其他", config.CATEGORIES)

    def test_config_constants(self):
        """測試系統基本常數設定"""
        self.assertEqual(config.INITIAL_STATUS, "待處理")
        self.assertEqual(config.MAX_DESC_LENGTH, 300)
        self.assertIn("高", config.URGENCY_LEVELS)
        self.assertIn("A棟", config.BUILDINGS)

    def test_create_repair_order_fake_ai(self):
        """測試建立報修單（使用假 AI 離線模式）"""
        result = logic.create_repair_order("A棟二樓走廊的冷氣不會冷", use_fake_ai=True)
        self.assertIsNotNone(result)

    def test_create_repair_order_empty_desc(self):
        """測試空白描述是否能正常回傳提示或不當機"""
        result = logic.create_repair_order("", use_fake_ai=True)
        self.assertIsNotNone(result)


if __name__ == "__main__":
    unittest.main()