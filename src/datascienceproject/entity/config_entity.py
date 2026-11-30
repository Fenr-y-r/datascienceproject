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