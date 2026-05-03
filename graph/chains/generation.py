from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langsmith import Client

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
prompt = Client().pull_prompt(
	"rlm/rag-prompt", dangerously_pull_public_prompt=True
)

generation_chain = prompt | llm | StrOutputParser()