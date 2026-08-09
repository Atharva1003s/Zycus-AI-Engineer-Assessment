# Zycus AI Assessment

AI-powered support ticket and account health analysis system built using Python, LangChain, RAG, FAISS, and Google Gemini.

## Overview

This project implements two AI tasks:

1. **Task 1 — Support Ticket Intelligence**
   - Classifies support tickets
   - Identifies product, category, and priority
   - Retrieves relevant knowledge-base information
   - Assigns the appropriate support team
   - Generates a draft customer response

2. **Task 2 — Account Health Analysis**
   - Analyzes customer account information
   - Determines account health
   - Identifies usage trends
   - Analyzes open tickets and escalation signals
   - Generates an account health brief with risks and talking points

The project also includes an automated evaluation harness for both tasks.

---

## Project Structure

```text
Zycus-AI-Assessment/
│
├── app/
│   ├── task1.py
│   └── task2.py
│
├── data/
│   ├── tickets.json
│   ├── accounts.json
│   └── ...
│
├── tests/
│   └── evaluation_cases.py
│
├── utils/
│   └── rag.py
│
├── faiss_index/
│   ├── index.faiss
│   └── index.pkl
│
├── evaluation_results/
│   ├── task1_results.json
│   └── task2_results.json
│
├── evaluation.py
├── eval_report.md
├── design_note.md
├── requirements.txt
├── .env.example
└── README.md