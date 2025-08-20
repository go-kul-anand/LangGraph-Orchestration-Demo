from langchain_ollama import ChatOllama

researcher = ChatOllama(model="llama3")

def research_node(state):
    user_query = state["user_input"]
    print(f"🟢 [Researcher] Received query: {user_query}")  # DEBUG
    result = researcher.invoke(f"Find key points about: {user_query}")
    print(f"🟢 [Researcher] Output: {result.content[:200]}...")  # DEBUG
    return {"research": result.content}
