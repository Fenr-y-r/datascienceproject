from src.datascienceproject import logger
from sklearn.model_selection import train_test_split
import os
from src.datascienceproject.entity.config_entity import DatatransformationConfig
import pandas as pd

class DataTransformation:
    def __init__(self,config: DatatransformationConfig):
        self.config=config
        
    def train_test_splitting(self):
            data=pd.read_csv(self.config.data_path)
            train,test=train_test_split(data)
            train.to_csv(os.path.join(self.config.root_dir,"train.csv"),index=False)
            test.to_csv(os.path.join(self.config.root_dir,"test.csv"),index=False)
            logger.info("splitted data into train-test splits")
            logger.info(train.shape)
            logger.info(test.shape)
            print(train.shape)
            print(test.shape)