from llama_cpp import Llama

llm = Llama(model_path="models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf", n_threads=4, n_ctx=1024)
output = llm(prompt="Summarize: The Raspberry Pi 4B is a small computer...", max_tokens=100)
print(output["choices"][0]["text"])
