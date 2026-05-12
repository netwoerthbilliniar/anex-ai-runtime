import chromadb
from sentence_transformers import SentenceTransformer
from datetime import datetime
import uuid

# ==================================================
# 🧠 PERSISTENT CHROMA DATABASE
# ==================================================

client = chromadb.PersistentClient(path="./memory_db")

collection = client.get_or_create_collection(
    name="anex_memory"
)

# ==================================================
# 🧠 EMBEDDING MODEL
# ==================================================

model = SentenceTransformer("all-MiniLM-L6-v2")

# ==================================================
# 💾 SAVE MEMORY
# ==================================================

def save_memory(text):

    try:

        # ❌ ignore empty memory
        if not text.strip():
            return

        # 🧠 embedding
        embedding = model.encode(text).tolist()

        # 🕒 timestamp
        timestamp = str(datetime.now())

        # 🆔 unique id
        memory_id = str(uuid.uuid4())

        # 💾 save
        collection.add(
            documents=[text],
            embeddings=[embedding],
            ids=[memory_id],
            metadatas=[
                {
                    "timestamp": timestamp
                }
            ]
        )

        print(f"✅ Memory Saved: {text[:50]}")

    except Exception as e:

        print("Memory Save Error:", e)


# ==================================================
# 🔍 SEARCH MEMORY
# ==================================================

def search_memory(query, n_results=5):

    try:

        if not query.strip():
            return []

        # 🧠 embed query
        embedding = model.encode(query).tolist()

        # 🔍 search
        results = collection.query(
            query_embeddings=[embedding],
            n_results=n_results
        )

        # 📦 extract docs
        documents = results.get("documents", [])

        if len(documents) > 0:

            return documents[0]

        return []

    except Exception as e:

        print("Memory Search Error:", e)

        return []


# ==================================================
# 🧹 DELETE ALL MEMORY
# ==================================================

def clear_memory():

    try:

        global collection

        client.delete_collection("anex_memory")

        collection = client.get_or_create_collection(
            name="anex_memory"
        )

        print("🧹 Memory cleared.")

    except Exception as e:

        print("Memory Clear Error:", e)


# ==================================================
# 📜 VIEW RECENT MEMORIES
# ==================================================

def get_recent_memories(limit=10):

    try:

        results = collection.get()

        docs = results.get("documents", [])

        return docs[-limit:]

    except Exception as e:

        print("Recent Memory Error:", e)

        return []