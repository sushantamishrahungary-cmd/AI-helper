import requests
import subprocess

def search_pypi(query, limit=5):
    url = f"https://pypi.org/search/?q={query}"
    # Could use pypi-simple or pypi.org JSON API wrappers
    # For now, just a placeholder
    return [f"Possible package for {query}"]

def query_LLM(prompt):
    result = subprocess.run(
        ["ollama", "run", "deepseek-coder-v2:16b"],
        input=prompt.encode(),
        stdout=subprocess.PIPE
    )
    return result.stdout.decode()

def get_library_suggestions(task_description):
    # Step 1: Ask Ollama to get keywords
    keywords = query_LLM(f"Extract keywords for library search from: {task_description}")
    keywords_list = [k.strip() for k in keywords.split(",") if k.strip()]

    # Step 2: Search PyPI for each keyword
    libs = []
    for kw in keywords_list:
        libs.extend(search_pypi(kw))

    # Step 3: Ask Ollama to produce imports
    lib_info = "\n".join(libs)
    final_prompt = f"Given the following libraries:\n{lib_info}\nSuggest relevant imports."
    return query_LLM(final_prompt)

if __name__ == "__main__":
    task = input("What are you building? ")
    print(get_library_suggestions(task))