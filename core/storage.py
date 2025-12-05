import json
import os
from datetime import datetime

class DataStorage:
    """数据存储类"""
    
    def __init__(self, output_dir, output_file):
        self.output_dir = output_dir
        self.output_file = output_file
        self._ensure_output_dir()
    
    def _ensure_output_dir(self):
        """确保输出目录存在"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def save_to_json(self, data, ensure_ascii=False, indent=2):
        """保存数据到JSON文件"""
        output_path = os.path.join(self.output_dir, self.output_file)
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=ensure_ascii, indent=indent)
            
            print(f"数据已保存到: {output_path}")
            return True
            
        except Exception as e:
            print(f"保存数据失败: {e}")
            return False
    
    def save_metadata(self, total_jobs, search_keyword):
        """保存爬虫元数据"""
        metadata = {
            'crawl_time': datetime.now().isoformat(),
            'total_jobs': total_jobs,
            'search_keyword': search_keyword,
            'data_file': self.output_file
        }
        
        metadata_file = os.path.join(
            self.output_dir, 
            f"metadata_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)