import os
import glob
import numpy as np
from sentence_transformers import SentenceTransformer
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

console = Console()

class SimpleRAG:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.documents = []
        self.doc_names = []
        self.embeddings = None
        
        # Load a small, fast model for CPU usage
        console.print("[yellow]Loading Embedding Model (all-MiniLM-L6-v2)...[/yellow]")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')

    def ingest_data(self):
        """Reads markdown files and embeds them."""
        files = glob.glob(os.path.join(self.data_dir, "*.md"))
        console.print(f"[blue]Found {len(files)} documents to index...[/blue]")
        
        for fpath in files:
            with open(fpath, "r") as f:
                content = f.read()
                self.documents.append(content)
                self.doc_names.append(os.path.basename(fpath))
        
        if self.documents:
            # Create embeddings
            self.embeddings = self.model.encode(self.documents)
            console.print(f"[green]Successfully indexed {len(self.documents)} documents![/green]")
        else:
            console.print("[red]No documents found in data/ folder![/red]")

    def search(self, query, top_k=1):
        """Finds the most relevant document for a query."""
        if self.embeddings is None:
            return []
            
        query_embedding = self.model.encode([query])
        
        # Calculate Cosine Similarity
        # (A . B) / (|A| * |B|)
        # Since SentenceTransformer embeddings are normalized, we can just do dot product
        similarities = np.dot(self.embeddings, query_embedding.T).flatten()
        
        # Get top k indices
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            results.append({
                "doc_name": self.doc_names[idx],
                "score": float(similarities[idx]),
                "content": self.documents[idx]
            })
        return results

    def generate_answer(self, query, context):
        """
        Simulates an LLM answer generation using the retrieved context.
        In a real app, this would send `query + context` to OpenAI/Anthropic.
        """
        # Mock Logic for POC
        return f"""
Here is the relevant procedure found in **{context['doc_name']}** (Confidence: {context['score']:.2f}):

{context['content'][:300]}... [truncated]

**AI Summary:**
To address your query about "{query}", you should follow the steps outlined above. 
Crucially, ensure you notify the team before starting any restart sequences.
"""

def main():
    rag = SimpleRAG()
    rag.ingest_data()
    
    console.print("\n[bold]🤖 Ops-RAG Copilot Ready! (Type 'exit' to quit)[/bold]")
    
    while True:
        user_query = console.input("\n[bold cyan]Ask a question:[/bold cyan] ")
        if user_query.lower() in ["exit", "quit"]:
            break
            
        results = rag.search(user_query)
        
        if results:
            best_match = results[0]
            if best_match['score'] < 0.2:
                console.print("[red]I couldn't find any relevant runbooks for that.[/red]")
            else:
                answer = rag.generate_answer(user_query, best_match)
                console.print(Panel(Markdown(answer), title="RAG Response"))
        else:
            console.print("[red]No data indexed.[/red]")

if __name__ == "__main__":
    main()
