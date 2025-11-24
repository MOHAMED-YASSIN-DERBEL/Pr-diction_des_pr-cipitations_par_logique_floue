# routes/__init__.py
from .web import web_bp, init_predictor as init_web_predictor
from .api import api_bp, init_predictor as init_api_predictor

__all__ = ['web_bp', 'api_bp', 'init_web_predictor', 'init_api_predictor']
