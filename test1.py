from llama_cpp import Llama

llm = Llama(model_path="models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf", n_threads=4, n_ctx=512)
result = llm("Tell me a short summary of the Raspberry Pi 4B.", max_tokens=50)
print(result["choices"][0]["text"])
