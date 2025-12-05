import time
import random
from urllib.parse import urlencode

def random_delay(min_delay=1, max_delay=3):
    """随机延迟"""
    time.sleep(random.uniform(min_delay, max_delay))

def build_url(base_url, params):
    """构建带参数的URL"""
    return f"{base_url}?{urlencode(params)}"

def sanitize_text(text):
    """清理文本数据"""
    if not text:
        return ""
    return text.strip().replace('\n', ' ').replace('\r', ' ')