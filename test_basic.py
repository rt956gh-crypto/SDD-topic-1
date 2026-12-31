import config


def test_categories_exist():
    assert isinstance(config.CATEGORIES, list)
    assert len(config.CATEGORIES) > 0
