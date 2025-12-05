from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from utils.logger import setup_logger
import time
import json

class ZhiLianSeleniumSpider:
    """基于Selenium的智联招聘爬虫"""
    
    def __init__(self, config, search_params):
        self.config = config
        self.search_params = search_params
        self.logger = setup_logger()
        
        # 初始化Chrome浏览器
        options = webdriver.ChromeOptions()
        options.add_argument('--headless')  # 无头模式
        options.add_argument('--disable-gpu')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument(f'--user-agent={config["HEADERS"]["User-Agent"]}')
        
        self.service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=self.service, options=options)
        self.driver.set_page_load_timeout(config['TIMEOUT'])
    
    def crawl_jobs(self, max_pages=5):
        """爬取职位数据"""
        all_jobs = []
        
        for page in range(1, max_pages + 1):
            self.logger.info(f"正在爬取第 {page} 页...")
            
            try:
                # 构建搜索URL
                search_url = f"https://sou.zhaopin.com/?jl={self.search_params['cityId']}&kw={self.search_params['kw']}&kt={self.search_params['kt']}&sf=0&st=0"
                
                # 如果不是第一页，添加分页参数
                if page > 1:
                    search_url += f"&p={page}"
                
                self.logger.info(f"请求URL: {search_url}")
                self.driver.get(search_url)
                
                # 等待页面加载完成
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.CLASS_NAME, "joblist-box__item"))
                )
                
                # 获取页面内容
                page_source = self.driver.page_source
                self.logger.info(f"页面加载完成，内容长度: {len(page_source)}")
                
                # 解析职位数据（使用新的选择器）
                jobs = self.parse_page()
                all_jobs.extend(jobs)
                self.logger.info(f"第 {page} 页爬取完成，获取到 {len(jobs)} 个职位")
                
                # 如果没有获取到职位，退出循环
                if len(jobs) == 0:
                    break
                
                # 随机延迟
                time.sleep(2)
                
            except Exception as e:
                self.logger.error(f"爬取第 {page} 页时发生错误: {e}")
                continue
        
        # 关闭浏览器
        self.driver.quit()
        
        self.logger.info(f"爬取完成，总共获取到 {len(all_jobs)} 个职位")
        return all_jobs
    
    def parse_page(self):
        """解析页面中的职位数据"""
        jobs = []
        
        try:
            # 直接使用JavaScript获取页面中的职位数据
            # 这是最可靠的方式，因为它在页面加载完成后一次性获取所有数据
            self.logger.info("使用JavaScript获取职位数据...")
            
            # 执行JavaScript获取职位数据
            job_data = self.driver.execute_script("""
                // 查找所有可能的职位卡片
                const jobCards = document.querySelectorAll('[class*="job"], [class*="position"]');
                console.log('找到的职位卡片数量:', jobCards.length);
                
                const jobs = [];
                
                // 遍历职位卡片
                jobCards.forEach(card => {
                    // 查找职位标题和链接
                    const titleLink = card.querySelector('a[href*="job"]') || card.querySelector('a[href*="position"]');
                    if (!titleLink) return;
                    
                    const jobTitle = titleLink.textContent.trim();
                    const jobUrl = titleLink.href;
                    
                    // 查找公司名称
                    const companyElem = card.querySelector('[class*="company"], .company-name');
                    const companyName = companyElem ? companyElem.textContent.trim() : '';
                    
                    // 查找薪资
                    const salaryElem = card.querySelector('[class*="salary"], .job-salary');
                    const salary = salaryElem ? salaryElem.textContent.trim() : '';
                    
                    // 查找地点
                    const locationElem = card.querySelector('[class*="location"], [class*="city"], .job-location');
                    const city = locationElem ? locationElem.textContent.trim() : '';
                    
                    // 查找职位详情
                    const detailElem = card.querySelector('[class*="detail"], [class*="info"], .job-info');
                    const jobDetails = detailElem ? detailElem.textContent.trim() : '';
                    
                    // 只添加有实际内容的职位
                    if (jobTitle && jobUrl) {
                        jobs.push({
                            job_title: jobTitle,
                            company_name: companyName,
                            salary: salary,
                            city: city,
                            job_details: jobDetails,
                            job_url: jobUrl
                        });
                    }
                });
                
                console.log('解析到的职位数量:', jobs.length);
                return jobs;
            """)
            
            self.logger.info(f"使用JavaScript解析到 {len(job_data)} 个职位")
            
            # 返回解析到的职位数据
            jobs = job_data
            
        except Exception as e:
            self.logger.error(f"解析页面时发生错误: {e}")
            import traceback
            traceback.print_exc()
        
        return jobs