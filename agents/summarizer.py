from langchain_ollama import ChatOllama

summarizer = ChatOllama(model="llama3")

def summarize_node(state):
    research = state["research"]
    print("🟡 [Summarizer] Got research results, summarizing...")  # DEBUG
    result = summarizer.invoke(f"Summarize this in simple words:\n\n{research}")
    print(f"🟡 [Summarizer] Output: {result.content[:200]}...")  # DEBUG
    return {"summary": result.content}
