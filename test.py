import asyncio
from mcp_client_test import tavily_mcp_search

if __name__=="__main__":
    asyncio.run(tavily_mcp_search("What is langgraph?"))