"""MCP Recommender - A smart MCP server recommendation system."""

__version__ = "0.1.0"
__author__ = "CodeBuddy"
__email__ = "codebuddy@tencent.com"
__description__ = "A smart MCP server to recommend other MCPs based on your needs."

from .server import recommender, create_server

__all__ = ["recommender", "create_server", "__version__"]