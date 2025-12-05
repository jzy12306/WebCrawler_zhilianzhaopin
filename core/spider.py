import requests
from urllib.parse import urlencode
from utils.logger import setup_logger
from utils.helpers import random_delay, build_url

class ZhiLianSpider:
    """智联招聘爬虫"""
    
    def __init__(self, config, search_params):
        self.config = config
        self.search_params = search_params
        self.logger = setup_logger()
        self.session = requests.Session()
        self.session.headers.update(config['HEADERS'])
    
    def crawl_jobs(self, max_pages=5):
        """爬取职位数据"""
        all_jobs = []
        
        for page in range(1, max_pages + 1):
            self.logger.info(f"正在爬取第 {page} 页...")
            
            try:
                # 构建请求参数
                params = self.search_params.copy()
                params['start'] = (page - 1) * self.search_params['pageSize']
                
                # 打印请求URL（重要调试信息）
                request_url = build_url(self.config['BASE_URL'], params)
                self.logger.info(f"请求URL: {request_url}")
                
                # 发送请求
                response = self.session.get(
                    self.config['BASE_URL'],
                    params=params,
                    timeout=self.config['TIMEOUT']
                )
                
                # 打印响应状态码和部分内容
                self.logger.info(f"响应状态码: {response.status_code}")
                self.logger.info(f"响应内容长度: {len(response.text)}")
                self.logger.info(f"响应内容前500字符: {response.text[:500]}")
                
                # 检查请求状态
                if response.status_code == 200:
                    jobs = self.parse_response(response.text)
                    all_jobs.extend(jobs)
                    self.logger.info(f"第 {page} 页爬取完成，获取到 {len(jobs)} 个职位")
                    
                    # 如果解析到0个职位，打印原始数据中的results数量
                    if len(jobs) == 0:
                        import json
                        try:
                            data = json.loads(response.text)
                            results_count = len(data.get('data', {}).get('results', []))
                            self.logger.info(f"原始数据中的results数量: {results_count}")
                        except:
                            self.logger.info("无法解析原始JSON数据")
                else:
                    self.logger.warning(f"请求失败，状态码: {response.status_code}")
                
                # 随机延迟，避免被封
                random_delay(1, 2)
                
            except requests.RequestException as e:
                self.logger.error(f"请求异常: {e}")
                continue
            except Exception as e:
                self.logger.error(f"爬取第 {page} 页时发生错误: {e}")
                continue
        
        self.logger.info(f"爬取完成，总共获取到 {len(all_jobs)} 个职位")
        return all_jobs
    
    def parse_response(self, response_text):
        """解析响应数据"""
        from core.parser import DataParser
        return DataParser.parse_job_list(response_text)