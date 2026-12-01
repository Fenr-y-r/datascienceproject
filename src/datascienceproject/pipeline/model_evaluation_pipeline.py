from src.datascienceproject.config.configuration import ConfigurationManager
from src.datascienceproject.components.model_evaluation import ModelEvaluation
from src.datascienceproject import logger

Stage_Name= "Model evaluator stage"

class ModelEvaluatorPipeline:
    def __init__(self):
        pass
    
    def initiate_model_evaluation(self):
        config=ConfigurationManager()
        model_evaluation_config=config.get_model_evaluation_config()
        model_evaluator=ModelEvaluation(model_evaluation_config)
        model_evaluator.log_into_mlflow()