from dataclasses import dataclass
from pathlib import Path

@dataclass
class DataIngestionconfig:
    root_dir:Path
    source_URL:str
    local_data_file:Path
    unzip_dir: Path
    
@dataclass
class DataValidationConfig:
    root_dir:Path
    status_file:str
    raw_data_dir:Path
    all_schema:dict
    
@dataclass
class DatatransformationConfig:
    root_dir: Path
    data_path: Path

@dataclass
class Modeltrainerconfig:
    root_dir: Path
    train_data: Path
    test_data: Path
    model_name: str
    alpha: float
    l1_ratio: float
    target_column: str

@dataclass
class ModelEvaluationConfig:
    root_dir: Path
    test_data: Path
    model_path: Path
    metric_file: Path
    all_params: dict
    target_column: str
    mlflow_uri: str | None