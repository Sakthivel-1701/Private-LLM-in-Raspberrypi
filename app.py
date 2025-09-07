import os
from flask import Flask, request, render_template, Response, redirect, url_for
from llama_cpp import Llama
from sentence_transformers import SentenceTransformer
import chromadb
import ingest

# Disable Chroma telemetry noise
os.environ["CHROMA_TELEMETRY_ENABLED"] = "false"

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ChromaDB setup
client = chromadb.PersistentClient(path="db")
collection = client.get_or_create_collection("docs")

# Embedding model
embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# LLM setup (TinyLLaMA model)
MODEL_PATH = "models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf"
llm = Llama(
    model_path=MODEL_PATH,
    n_threads=4,
    n_ctx=1024,
    verbose=False,
)


@app.route("/", methods=["GET"])
def index():
    # render chat UI
    return render_template("upload.html")


@app.route("/", methods=["POST"])
def upload_pdf():
    if "pdf" not in request.files:
        return "No file uploaded", 400

    file = request.files["pdf"]
    if file.filename == "":
        return "Empty filename", 400

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)
    ingest.ingest_pdf(file_path)

    return "PDF uploaded and ingested successfully!"


@app.route("/query", methods=["POST"])
def query():
    question = request.form["question"]
    embedding = embedder.encode([question])
    results = collection.query(query_embeddings=embedding.tolist(), n_results=3)

    context = "\n".join(results["documents"][0]) if results["documents"] else ""
    prompt = f"Use this context to answer the question:\n{context}\n\nQuestion: {question}\nAnswer:"

    def generate():
        answer = ""
        for out in llm(prompt, max_tokens=200, stream=True):
            token = out["choices"][0]["text"]
            answer += token
            yield token  # send tokens as they’re generated

    return Response(generate(), mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
