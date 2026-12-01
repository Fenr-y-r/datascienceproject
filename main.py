from src.datascienceproject import logger
from src.datascienceproject.pipeline.data_ingestion_pipeline import DataIngestionPipeline
from src.datascienceproject.pipeline.data_validation_pipeline import DataValidationPipeline
from src.datascienceproject.pipeline.data_transformation_pipeline import DataTransformationPipeline
from src.datascienceproject.pipeline.model_trainer_pipeline import ModelTrainerPipeline
from src.datascienceproject.pipeline.model_evaluation_pipeline import ModelEvaluatorPipeline

STAGE_NAME="Data Ingestion stage"
try:
        logger.info(f">>>> stage {STAGE_NAME} started <<<<<<")
        obj=DataIngestionPipeline()
        obj.initiate_data_ingestion()
        logger.info(f">>>> stage {STAGE_NAME} complete <<<<<<")
except Exception as e:
    logger.exception(e)
    raise e

Stage_name="Data Validation Stage"

try:
        logger.info(f">>>> Stage {Stage_name} started <<<<<<<<")
        obj=DataValidationPipeline()
        obj.initiate_data_validation()
        logger.info(f">>>>> stage {Stage_name} completed <<<<<<")
except Exception as e:
        logger.exception(e)
        raise e 


Stage_name="Data Transformation Stage"

try:
        logger.info(f">>>> Stage {Stage_name} started <<<<<<<<")
        obj=DataTransformationPipeline()
        obj.initiate_data_transformation()
        logger.info(f">>>>> stage {Stage_name} completed <<<<<<")
except Exception as e:
        logger.exception(e)
        raise e 

Stage_name ="Model training stage"

try:
        logger.info(f">>>> Stage {Stage_name} started <<<<<<<<")
        obj=ModelTrainerPipeline()
        obj.initiate_model_training()
        logger.info(f">>>>> stage {Stage_name} completed <<<<<<")
except Exception as e:
        logger.exception(e)
        raise e 

Stage_name = "Model evaluator stage"

try:
        logger.info(f">>>> Stage {Stage_name} started <<<<<<<<")
        obj=ModelEvaluatorPipeline()
        obj.initiate_model_evaluation()
        logger.info(f">>>> Stage {Stage_name} completed <<<<<<<<")
except Exception as e:
        logger.exception(e)
        raise e
