import json
from utils.helpers import sanitize_text

class DataParser:
    """数据解析器"""
    
    @staticmethod
    def parse_job_list(response_text):
        """解析职位列表"""
        try:
            data = json.loads(response_text)
            jobs = data.get('data', {}).get('results', [])
            parsed_jobs = []
            
            for job in jobs:
                parsed_job = DataParser._parse_single_job(job)
                if parsed_job:
                    parsed_jobs.append(parsed_job)
            
            return parsed_jobs
            
        except json.JSONDecodeError as e:
            print(f"JSON解析错误: {e}")
            return []
    
    @staticmethod
    def _parse_single_job(job_data):
        """解析单个职位信息"""
        try:
            # 提取关键信息
            job = {
                'job_title': sanitize_text(job_data.get('jobName')),
                'company_name': sanitize_text(job_data.get('company', {}).get('name')),
                'company_size': job_data.get('company', {}).get('size', {}).get('name'),
                'company_type': job_data.get('company', {}).get('type', {}).get('name'),
                'city': job_data.get('city', {}).get('display'),
                'salary': sanitize_text(job_data.get('salary')),
                'work_experience': job_data.get('workingExp', {}).get('name'),
                'education': job_data.get('eduLevel', {}).get('name'),
                'job_type': job_data.get('emplType', {}).get('name'),
                'welfare_tags': job_data.get('welfare', []),
                'publish_date': job_data.get('updateDate'),
                'job_url': job_data.get('positionURL'),
                'latitude': job_data.get('latitude'),
                'longitude': job_data.get('longitude')
            }
            
            # 清理空值
            job = {k: v for k, v in job.items() if v not in [None, '', []]}
            return job
            
        except Exception as e:
            print(f"解析职位数据错误: {e}")
            return None