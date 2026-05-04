# Product-Review-Dashboard-with-LLM-Categorization-Python
Interactive Streamlit dashboard with LLM-based product categorization and review analysis

# LLM-Powered Product Review Dashboard

This project demonstrates how Large Language Models (LLMs) can be used to transform unstructured product data and build an interactive analytics dashboard.

---

## Project Overview

The project consists of two main parts:

1. **LLM-based product categorization**
2. **Interactive dashboard for review analysis**

---

## LLM Product Categorization

Product names in the dataset were long and inconsistent, making analysis difficult.

To solve this, an LLM (Llama3 via Ollama) was used to classify each product into a structured category:

- Product type (Clothing, Footwear, Accessories, etc.)
- Usage type (Casual, Formal, Office, Kids, etc.)

Example:
- "Men's Slim Fit Cotton Shirt" → **Casual Clothing**
- "Women's Gold Necklace Set" → **Luxury Jewelry**

This approach turns unstructured text into structured features for analysis.

---

## Dashboard (Streamlit)

An interactive dashboard was built using Streamlit to explore product reviews.

### Features:

- 🔍 Filter by:
  - Product type
  - Usage type
  - Rating category (Low / Medium / High)

- View latest review per product  
- Identify lowest historical rating (risk indicator)  
- Interactive table with product selection  
- Full review display (title, date, rating, text)

---

## Business Use Case

This tool helps product managers:

- Identify low-performing products
- Monitor recent customer feedback
- Analyze patterns across product categories
- Support data-driven decisions

---

## Tech Stack

- Python
- Pandas
- Streamlit
- LangChain
- Ollama (Llama3)
- st-aggrid

---

## How to Run

```bash
pip install streamlit pandas langchain-ollama st-aggrid
streamlit run app.py
