from dotenv import load_dotenv
load_dotenv()
import json
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.tools import tool
from langchain_mistralai import ChatMistralAI
from rich import print
from langchain_core.output_parsers import StrOutputParser
llm=ChatMistralAI(model_name="mistral-small-2506")
search_tool=TavilySearchResults(
    max_results=5
)
prompt=ChatPromptTemplate.from_template(
''' You are an helpful assistant that sumamrizes the news
given to you in bullet points, here is the news: 
{query}'''
)
parser=StrOutputParser()
@tool
def search(query: str)-> str:
    """
    This tool is used to search for current news."""
    news_results=search_tool.run(query)
    return news_results

llm_with_tools=llm.bind_tools([search])
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
result=llm_with_tools.invoke("latest ai news of 2026")
history=[HumanMessage(content="latest ai news of 2026")]
history.append(result)
tools={
    "search":search
}
if result.tool_calls:
    tool_call=result.tool_calls[0]['name']

tool_result=tools[tool_call].invoke(result.tool_calls[0]['args'])
print(tool_result)
print(type(tool_result))
history.append(ToolMessage(
    content=json.dumps(tool_result),  # converts list to proper JSON string
    tool_call_id=result.tool_calls[0]['id']
))
final_prompt=prompt.invoke({"query":tool_result})
history.append(HumanMessage(content=final_prompt.to_string()))    
final_Response=llm.invoke(history)
print(final_Response.content)
