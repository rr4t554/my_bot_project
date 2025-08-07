from src.my_bot.core.config import settings

def test_settings_defaults():
    assert settings.ENV in ("development", "production")
