# Ops-RAG Copilot

A "Chat with your Documentation" CLI tool demonstrating **Retrieval-Augmented Generation (RAG)** for DevOps.

## Concept
Instead of searching through folder hierarchies for the right "DB Restart" script, you ask the CLI:
> "How do I restart the primary postgres element?"

The tool:
1.  **Embeds** your question using a Transformer model.
2.  **Searches** a local vector index of your markdown runbooks.
3.  **Retrieves** the correct file (`db_restart.md`).
4.  **Synthesizes** an answer (Simulated for this POC).

## Tech Stack
-   **Sentence-Transformers** (Hugging Face `all-MiniLM-L6-v2`)
-   **Numpy** (Vector operations)
-   **Rich** (Terminal UI)

## Usage

1.  **Install**:
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: This installs PyTorch, which may take a moment).*

2.  **Run**:
    ```bash
    python rag_engine.py
    ```

3.  **Test Queries**:
    -   "How do I upgrade kubernetes?"
    -   "What is the rollback for postgres?"
