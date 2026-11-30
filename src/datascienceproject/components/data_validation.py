import pandas as pd
import os 
from dataclasses import dataclass
from pathlib import Path
from src.datascienceproject import logger
from src.datascienceproject.entity.config_entity import DataValidationConfig


class DataValidation:
    def __init__(self,config:DataValidationConfig):
        self.config=config
    def validate_all_columns(self) -> bool:
        try:
            validation_status= None
            data=pd.read_csv(self.config.raw_data_dir)
            all_columns=list(data.columns)
            all_schema=self.config.all_schema.keys()
            for col in all_columns:
                if col not in all_schema:
                    validation_status=False
                    with open(self.config.status_file,"w") as f:
                        f.write(f"validation status: {validation_status}")
                else: 
                    validation_status=True
                    with open(self.config.status_file,"w") as f:
                        f.write(f"validation status: {validation_status}")
            return validation_status   # type: ignore
        except Exception as e:
            raise e      


if __name__=="__main__":
    pass