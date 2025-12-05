import sys
import os

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.spider import ZhiLianSpider
from core.spider_selenium import ZhiLianSeleniumSpider
from core.storage import DataStorage
from config.settings import SPIDER_CONFIG, SEARCH_PARAMS, DATA_CONFIG

def main():
    """主函数"""
    print("=" * 50)
    print("智联招聘爬虫启动")
    print("=" * 50)
    
    try:
        # 选择爬虫类型：1-传统API爬虫（当前无法使用），2-Selenium爬虫（推荐）
        spider_type = 2  # 默认使用Selenium爬虫
        
        print(f"开始爬取关键词: {SEARCH_PARAMS['kw']}")
        print(f"使用爬虫类型: {'Selenium爬虫' if spider_type == 2 else '传统API爬虫'}")
        
        # 初始化爬虫
        if spider_type == 1:
            spider = ZhiLianSpider(SPIDER_CONFIG, SEARCH_PARAMS)
        else:
            spider = ZhiLianSeleniumSpider(SPIDER_CONFIG, SEARCH_PARAMS)
        
        # 爬取数据
        jobs = spider.crawl_jobs(max_pages=SPIDER_CONFIG['MAX_PAGES'])
        
        if not jobs:
            print("没有获取到任何职位数据，程序结束")
            return
        
        # 保存数据
        storage = DataStorage(
            DATA_CONFIG['OUTPUT_DIR'],
            DATA_CONFIG['OUTPUT_FILE']
        )
        
        # 保存职位数据
        success = storage.save_to_json(
            jobs,
            ensure_ascii=DATA_CONFIG['ENSURE_ASCII'],
            indent=DATA_CONFIG['INDENT']
        )
        
        if success:
            # 保存元数据
            storage.save_metadata(
                total_jobs=len(jobs),
                search_keyword=SEARCH_PARAMS['kw']
            )
            
            print("=" * 50)
            print(f"爬虫执行完成！")
            print(f"获取职位数量: {len(jobs)}")
            print(f"数据文件: {DATA_CONFIG['OUTPUT_DIR']}/{DATA_CONFIG['OUTPUT_FILE']}")
            print("=" * 50)
        
    except KeyboardInterrupt:
        print("\n用户中断程序")
    except Exception as e:
        print(f"程序执行错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()