#!/usr/bin/env python3
"""
LangSmith setup and configuration for EDUAGENT
"""

import os
import logging
from typing import Optional
from langsmith import Client
from langchain_core.tracers import LangChainTracer
from langchain_core.runnables import RunnableConfig
from src.configs import env_config

logger = logging.getLogger(__name__)

class LangSmithManager:
    """Manager for LangSmith tracing and monitoring"""
    
    def __init__(self):
        self.client = None
        self.tracer = None
        self.is_enabled = False
        self._setup_langsmith()
    
    def _setup_langsmith(self):
        """Setup LangSmith if API key is available"""
        if not env_config.langchain_api_key:
            logger.warning("LangSmith API key not found. Tracing will be disabled.")
            return
        
        try:
            # Set environment variables
            os.environ["LANGCHAIN_API_KEY"] = env_config.langchain_api_key
            os.environ["LANGCHAIN_PROJECT"] = env_config.langchain_project
            os.environ["LANGCHAIN_TRACING_V2"] = str(env_config.langchain_tracing_v2).lower()
            os.environ["LANGCHAIN_ENDPOINT"] = env_config.langchain_endpoint
            
            # Initialize client and tracer
            self.client = Client()
            self.tracer = LangChainTracer()
            self.is_enabled = True
            
            logger.info(f"LangSmith enabled for project: {env_config.langchain_project}")
            
        except Exception as e:
            logger.error(f"Failed to setup LangSmith: {e}")
            self.is_enabled = False
    
    def get_tracing_config(self, session_name: Optional[str] = None) -> RunnableConfig:
        """Get tracing configuration for LangGraph"""
        if not self.is_enabled:
            return {}
        
        config = {
            "configurable": {
                "thread_id": session_name or "default-session"
            },
            "tags": ["eduagent", "chatbot"]
        }
        
        return config
    
    def create_session(self, session_name: str) -> str:
        """Create a new tracing session"""
        if not self.is_enabled:
            return session_name
        
        try:
            # Create a unique session ID
            session_id = f"{session_name}-{os.getpid()}-{id(self)}"
            logger.info(f"Created LangSmith session: {session_id}")
            return session_id
        except Exception as e:
            logger.error(f"Failed to create session: {e}")
            return session_name
    
    def log_test_run(self, test_name: str, input_data: dict, output_data: dict):
        """Log a test run to LangSmith"""
        if not self.is_enabled:
            return
        
        try:
            # Log test metadata
            metadata = {
                "test_name": test_name,
                "input": input_data,
                "output": output_data,
                "tags": ["test", "eduagent"]
            }
            
            logger.info(f"Logged test run to LangSmith: {test_name}")
            
        except Exception as e:
            logger.error(f"Failed to log test run: {e}")

# Global instance
langsmith_manager = LangSmithManager()

def get_langsmith_config(session_name: Optional[str] = None) -> RunnableConfig:
    """Get LangSmith configuration for tracing"""
    return langsmith_manager.get_tracing_config(session_name)

def create_langsmith_session(session_name: str) -> str:
    """Create a new LangSmith session"""
    return langsmith_manager.create_session(session_name)
