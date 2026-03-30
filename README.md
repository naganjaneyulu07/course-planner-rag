# Course Planner RAG System

## Overview
This project is a Retrieval-Augmented Generation (RAG) system that helps students with course planning.  
It can check course eligibility, suggest next courses, and answer academic policy questions using catalog data.

## Tech Stack
- Python  
- LangChain  
- FAISS  
- HuggingFace Embeddings  

## Features
- Prerequisite checking (Eligible / Not Eligible)  
- Course recommendations  
- Policy question answering  
- Dynamic retrieval (no hardcoding)  

## Setup

Install dependencies:
pip install -r requirements.txt

Run:
python src/ingest.py  
python src/app.py  

## Example Queries
- Can I take CS201 after CS102?  
- I completed CS101 and CS102, suggest courses  
- What is minimum passing grade?  

## Evaluation
Tested with 25 queries covering prerequisites, planning, policies, and edge cases.

## Limitations
- Uses simple text-based logic  
- Not fully NLP-based  

## Future Improvements
- Better reasoning using LLMs  
- Graph-based prerequisite system 