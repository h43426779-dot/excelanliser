from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
import paf
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage

@tool()
def excel():
    'this tool gives acess to data'
    return paf.strings
load_dotenv()

ai = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key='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',
)
agen=create_agent(
    model=ai,
    tools=[excel]
)
print(paf.strings)
q=input('enter you question')
response = agen.invoke({'messages':[HumanMessage(content=f'''Analyse the data according to this question: {q}

Return the answer as a Markdown table.
Do not return a dictionary or JSON.{q}''')]
})
answer=response['messages'][-1].content
print(answer)

use=input('do you wan to save the data')
import export
if use=='y':
    export.save(answer)

if use=='no':
    print('bay boss')