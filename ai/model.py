from langchain_openai import ChatOpenAI
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory



model = ChatOpenAI(
    model="gpt-4o-mini",   # or llama-3.3-70b-instruct, mistral-small, etc.
    openai_api_base="https://api.llm7.io/v1", #type:ignore
    api_key="not-needed"   # put anything, llm7 ignores it
)


store={}



def get_session_history(session_id: str) -> InMemoryChatMessageHistory:
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

BotConv = RunnableWithMessageHistory(
  model,
  get_session_history
)


conf = {"configurable": {"session_id": "user_123"}}

def aibot(msg,config=conf):
    output = BotConv.invoke(msg,config=config)
    return output.content