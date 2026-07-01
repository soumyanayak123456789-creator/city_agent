from dotenv import load_dotenv
load_dotenv()
import os, requests
from langchain.tools import tool
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from langchain_mistralai import ChatMistralAI
from tavily import TavilyClient
from rich import print
API_KEY = os.getenv("OPENWEATHER_API_KEY")
@tool
def get_weather(city:str)->str:
    '''this tool is used to get the weather in a city in India'''
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    response = requests.get(url)
    data=response.json()
    if response.status_code!=200:
        return f"Error: {data.get('message','Something went wrong')}"
    temp = data['main']['temp'] - 273.15
    description=data['weather'][0]['description']
    return f"The temperature in {city} is {temp} degrees Celsius and the weather is {description}"
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def get_news(city: str) -> str:
    '''this tool is used to get the latest news about in a city'''
    query=f"latest news in {city}"
    response=tavily_client.search(query=query,max_results=5)
    formatted_article=""
    results=response.get("results",[])
    if not results:
        return "No results found"
    for i,article in enumerate(results,1):
        formatted_article += f"{i}. {article['title']}\n"
        formatted_article += f"🔗 {article['url']}\n"
        formatted_article += f"📝 {article.get('content', 'No content available')[:200]}\n\n"

    return formatted_article

llm=ChatMistralAI(model_name="mistral-small-2506")
tools={
    "get_weather":get_weather,
    "get_news":get_news

}    
llm_with_tools=llm.bind_tools([get_weather,get_news])
messages=[]
print("-------------------------Welcome to City Intelligence System-------------------------")
print("-------------------------type 'exit' to exit------------------------------")
while True:
    user_input=input("You:")
    if user_input.lower()=='exit':
        break
    messages.append(HumanMessage(content=user_input))
    while True:
        result=llm_with_tools.invoke(messages)
        messages.append(result)
        if result.tool_calls:
            for tools_call in result.tool_calls:
                tool_name=tools_call['name']
                confirm=input(f"Do you want to use {tool_name}? (yes/no)")
                if confirm.lower()!='yes':
                    messages.append(HumanMessage(content="No, do not use this tool"))
                    break
                else:
                    tool_result=tools[tool_name].invoke(tools_call)
                    messages.append(tool_result)

        else:
            print(result.content)
            break            


