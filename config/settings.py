import os
from datetime import datetime

# 爬虫配置
SPIDER_CONFIG = {
    'BASE_URL': 'https://fe-api.zhaopin.com/c/i/sou',
    'HEADERS': {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Referer': 'https://sou.zhaopin.com/',
        'Origin': 'https://sou.zhaopin.com'
    },
    'TIMEOUT': 10,
    'DELAY': 1,  # 请求延迟，避免被封
    'MAX_PAGES': 5,  # 最大爬取页数 - 设置为5页
}


SEARCH_PARAMS = {
    'pageSize': 60,
    'cityId': 551,  # 重庆
    'workExperience': -1,  # 工作经验：-1=不限，1=无经验，2=1年以下，3=1-3年，4=3-5年，5=5-10年，6=10年以上
    'education': -1,  # 学历：-1=不限，1=初中及以下，2=中专/中技，3=高中，4=大专，5=本科，6=硕士，7=博士
    'companyType': -1,  # 公司类型
    'employmentType': -1,  # 工作类型
    'jobWelfareTag': -1,  # 福利标签
    'kw': '销售',  # 搜索关键词
    'kt': 3,
}

# 数据存储配置
DATA_CONFIG = {
    'OUTPUT_DIR': 'data',
    'OUTPUT_FILE': f'zhilian_sales_chongqing_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json',
    'ENSURE_ASCII': False,
    'INDENT': 2
}