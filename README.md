# TasteOfThebes-RAG

A simple Retrieval-Augmented Generation (RAG) system for searching and ranking restaurants using semantic search and reranking.

This project connects to a restaurant API (which I have implemented before: [TasteOfThebes-API](https://github.com/rasamie3/TasteOfThebes-API)) to fetch restaurant data, then allows you to search for the best matches using natural language queries.

---

## Features

- Fetches restaurant data from a REST API
- Converts restaurant records into searchable text
- Embeds and indexes data using vector stores (Chroma or FAISS) (Chroma is working better)
- Supports semantic search and reranking for better results
- Command-line interface for interactive querying

---

## Getting Started

1. **Clone this repo**
   ```bash
   git clone https://github.com/rasamie3/TasteOfThebes-RAG.git
   cd TasteOfThebes-RAG
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**

   Create a `.env` file in the project root with your API key:
   ```
   TOT_API_KEY=your_api_key_here
   ```

4. **Run the CLI**
   ```bash
   python -m TasteOfThebes-RAG.main
   ```

---

## Requirements

- Python 3.8+
- [TasteOfThebes-API](https://github.com/rasamie3/TasteOfThebes-API) running locally or remotely
