from workflow.graph import build_graph

if __name__ == "__main__":
    app = build_graph()

    query = "Tourist places in Tamil Nadu"
    result = app.invoke({"user_input": query})

    print("\n🔎 Research Results:\n", result.get("research"))
    print("\n📝 Final Summary:\n", result.get("summary"))
