from src.datascienceproject import logger
from src.datascienceproject.pipeline.data_ingestion_pipeline import DataIngestionPipeline


STAGE_NAME="Data Ingestion stage"
try:
        logger.info(f">>>> stage {STAGE_NAME} started <<<<<<")
        obj=DataIngestionPipeline()
        obj.initiate_data_ingestion()
        logger.info(f">>>> stage {STAGE_NAME} complete <<<<<<")
except Exception as e:
    logger.exception(e)
    raise e