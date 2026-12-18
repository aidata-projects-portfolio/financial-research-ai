# Financial Research AI

An AI-powered financial research platform that combines advanced Retrieval-Augmented Generation (RAG), automated financial data ingestion, and agentic AI to analyze publicly traded companies using authoritative financial documents.

## Overview

The project aims to provide a research platform capable of retrieving, analyzing, and comparing financial information through natural-language queries, with verifiable citations to original sources.

## Current Features

- SEC EDGAR API integration
- Company ticker-to-CIK resolution
- SEC filing discovery and filtering
- Historical filing retrieval
- Automated downloading of SEC filings

## Planned Features

- Financial document parsing and table extraction
- Multi-vector and hybrid retrieval
- Semantic reranking and metadata filtering
- Automated and on-demand document ingestion
- Structured financial data extraction using XBRL
- Agentic financial analysis using LangGraph
- Historical and multi-company comparisons
- Citation-grounded responses
- Retrieval and answer quality evaluation

## Technology Stack

- Python 3.12
- LangChain
- LangGraph
- OpenAI
- SEC EDGAR API
- uv

## Project Structure

```text
financial-research-ai/
├── src/
│   └── financial_research_ai/
│       ├── __init__.py
│       └── ingestion/
│           ├── __init__.py
│           └── sec_client.py
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting Started

Install project dependencies:

```bash
uv sync
```

Run the application:

```bash
uv run main.py
```

## Development Roadmap

- [x] SEC filing ingestion
- [ ] Document processing and chunking
- [ ] Basic RAG pipeline
- [ ] Advanced retrieval and reranking
- [ ] Structured financial data integration
- [ ] Agentic financial analysis
- [ ] Automated filing monitoring
- [ ] Testing and evaluation
- [ ] Web interface and deployment

## Project Status

Actively under development.