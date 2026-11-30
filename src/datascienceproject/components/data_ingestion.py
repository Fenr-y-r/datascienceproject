import requests
from src.datascienceproject import logger
import zipfile
import os
from src.datascienceproject.entity.config_entity import DataIngestionconfig
class DataIngestion:
    def __init__(self,config:DataIngestionconfig):
        self.config=config
        
    def download_file(self):
        if not os.path.exists(self.config.local_data_file):
            response = requests.get(self.config.source_URL, stream=True)
            response.raise_for_status()
            with open(self.config.local_data_file, "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            logger.info(f"{self.config.local_data_file} downloaded successfully")
        else:
            logger.info("file already exists")
    
    def extract_zipfile(self):
        unzip_path=self.config.unzip_dir
        os.makedirs(unzip_path,exist_ok=True)
        with zipfile.ZipFile(self.config.local_data_file,"r") as zip_ref:
            zip_ref.extractall(unzip_path)
        