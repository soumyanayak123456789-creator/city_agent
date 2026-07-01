from dotenv import load_dotenv
load_dotenv()
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
llm=ChatMistralAI(model_name="mistral-small-2506")
search_tool=TavilySearchResults(
    max_results=5
)
prompt=ChatPromptTemplate.from_template(
''' You are an helpful assistant that sumamrizes the news
given to you in bullet points, here is the news: 
{query}'''
)
from langchain_core.output_parsers import StrOutputParser
parser=StrOutputParser()
chain=prompt|llm|parser
news_results=search_tool.run("latest ai news of 2026")
results=chain.invoke({"query":news_results})
print(results)
print("-----------------------")
print(type(news_results))