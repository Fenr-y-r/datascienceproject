from src.datascienceproject.constants import *
from src.datascienceproject.utils.common import read_yaml, create_directories
from src.datascienceproject.entity.config_entity import DataIngestionconfig, DataValidationConfig, DatatransformationConfig, Modeltrainerconfig, ModelEvaluationConfig
import os
from dotenv import load_dotenv
load_dotenv()
class ConfigurationManager:
    def __init__(self,config_filepath=CONFIG_FILE_PATH,params_filepath=PARAM_FILE_PATH,schema_filepath=SCHEMA_FILE_PATH):
        self.config=read_yaml(config_filepath)
        self.params=read_yaml(params_filepath)
        self.schema=read_yaml(schema_filepath)
        
        create_directories([self.config.artifacts_root])
    
    def get_data_ingestion_config(self) -> DataIngestionconfig:
        config=self.config.data_ingestion
        create_directories([config.root_dir])
        data_ingestion_config=DataIngestionconfig(root_dir=config.root_dir,source_URL=config.source_URL,local_data_file=config.local_data_file,unzip_dir=config.unzip_dir)
        return data_ingestion_config

    def get_data_validation_config(self) -> DataValidationConfig:
        config=self.config.data_validation
        schema=self.schema.COLUMNS
        create_directories([config.root_dir])
        data_validation_config=DataValidationConfig(root_dir=config.root_dir,status_file=config.status_file,raw_data_dir=config.raw_data_dir,all_schema=schema)
        return data_validation_config    
    
    def get_data_transformation_config(self) -> DatatransformationConfig:
        config=self.config.data_transformation
        create_directories([config.root_dir])
        data_transformation_config=DatatransformationConfig(config.root_dir,data_path=config.data_path)
        return data_transformation_config
    
    def get_model_trainer_config(self) ->Modeltrainerconfig:
        config=self.config.model_trainer
        schema=self.schema.TARGET_COLUMN
        params=self.params.ElasticNet
        create_directories([config.root_dir])
        model_trainer_config=Modeltrainerconfig(
            root_dir=config.root_dir,
            train_data=config.train_data,
            test_data=config.test_data,
            model_name=config.model_name,
            alpha=params.alpha,
            l1_ratio=params.l1_ratio,
            target_column=schema.name
                                                )    
        return model_trainer_config
    def get_model_evaluation_config(self) -> ModelEvaluationConfig:
        config=self.config.model_evaluation
        schema=self.schema.TARGET_COLUMN
        params=self.params.ElasticNet
        create_directories([config.root_dir])
        model_evaluation_config=ModelEvaluationConfig(
            root_dir=config.root_dir,
            test_data=config.test_data,
            model_path=config.model_path,
            metric_file=config.metric_file,
            all_params=params,
            mlflow_uri=os.getenv("MLFLOW_TRACKING_URI"),
            target_column=schema.name
                                                        )
        return model_evaluation_config    