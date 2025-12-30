try:
    import chromadb
except ImportError:
    chromadb = None

try:
    from sentence_transformers import SentenceTransformer
    HAS_ML = True
except ImportError:
    HAS_ML = False
    print("SentenceTransformers not found. Running in heuristic mode.")

class RAGService:
    def __init__(self):
        self.client = None
        self.collection = None
        self.model = None

        if chromadb:
            try:
                self.client = chromadb.Client()
                self.collection = self.client.create_collection(name="user_tasks")
            except Exception as e:
                print(f"ChromaDB Init Failed: {e}")
        
        if HAS_ML:
             # Load a small model
             try:
                self.model = SentenceTransformer('all-MiniLM-L6-v2')
             except Exception as e:
                print(f"Failed to load model: {e}")

        # Seed some data
        self.seed_data()

    def seed_data(self):
        if not self.collection:
            return
        
        common_tasks = [
            ("Writing code in VS Code", "Copy, Paste, Save"),
            ("Reading article in Chrome", "Screenshot, Zoom In"),
            ("Editing document in Word", "Save, Undo, Copy"),
            ("Spreadsheet analysis", "Copy, Paste, Zoom Out"),
            ("Generic Desktop", "Open Notepad, Screenshot")
        ]
        
        for doc, res in common_tasks:
            self.add_task_context(doc, res)

    def add_task_context(self, task_description, execution_data):
        if not self.collection:
            return
            
        try:
            embeddings = None
            if self.model:
                embeddings = self.model.encode([task_description]).tolist()
                
            self.collection.add(
                documents=[task_description],
                metadatas=[{"result": execution_data}],
                ids=[str(hash(task_description + execution_data))],
                embeddings=embeddings
            )
        except Exception as e:
            print(f"Error adding to RAG: {e}")

    def get_suggestion(self, current_context):
        if not current_context:
            return "Try pressing Ctrl+Space to see actions."
            
        # Heuristic fallback
        current_context_lower = current_context.lower()
        if "code" in current_context_lower or "py" in current_context_lower:
            return "Suggestions: Save, Format, Run"
        if "chrome" in current_context_lower or "edge" in current_context_lower:
            return "Suggestions: New Tab, Screenshot, Zoom"
        if "notepad" in current_context_lower:
            return "Suggestions: Save, Find, Replace"

        # ML Retrieval
        if self.collection and self.model:
            try:
                embeddings = self.model.encode([current_context]).tolist()
                results = self.collection.query(
                    query_embeddings=embeddings,
                    n_results=1
                )
                if results['metadatas'] and results['metadatas'][0]:
                    return f"Based on context: {results['metadatas'][0][0]['result']}"
            except Exception as e:
                print(f"RAG Query Error: {e}")
        
        return "Explore shortcuts in the menu."

# Singleton
rag = RAGService()
