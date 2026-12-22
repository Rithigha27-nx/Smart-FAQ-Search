# Smart FAQ Search Using Embeddings

## Project Overview

Smart FAQ Search is an AI-powered information retrieval system that finds relevant Frequently Asked Questions (FAQs) based on the meaning of a user's query rather than relying only on exact keyword matches.

This project was developed as Task 3 of the InternJourneys Generative AI Internship.

## Features

- Semantic search using sentence embeddings.
- Keyword search using TF-IDF.
- Cosine similarity-based ranking.
- Top three matching FAQs with answers and similarity scores.
- Comparison between keyword search and semantic search.
- Interactive user input system.
- No API key required.

## Technologies Used

- Python
- Sentence Transformers
- Scikit-learn
- NumPy
- JSON
- Google Colab
- GitHub

## Pretrained Model

The project uses the `all-MiniLM-L6-v2` pretrained SentenceTransformer model to convert sentences into 384-dimensional numerical embeddings that capture semantic information.

## Project Workflow

1. Create and load the FAQ dataset.
2. Extract questions and answers.
3. Load the pretrained SentenceTransformer model.
4. Generate embeddings for FAQ questions.
5. Generate TF-IDF vectors for keyword search.
6. Accept the user's query.
7. Convert the query into numerical vectors.
8. Calculate cosine similarity scores.
9. Rank and display the top three matching FAQs.
10. Compare keyword search and semantic search results.

## Keyword Search vs Semantic Search

| Feature | Keyword Search | Semantic Search |
|---|---|---|
| Technique | TF-IDF | Sentence Embeddings |
| Matching basis | Word overlap | Semantic similarity |
| Vector representation | Sparse matrix | Dense NumPy array |
| Vector dimensions | Vocabulary size | 384 |
| Numerical values | Word frequency and importance | Learned semantic features |
| Handling related meanings | Limited | Generally better |
| Similarity metric | Cosine similarity | Cosine similarity |

### Example

**User Query:** I forgot my login code.

**Intended Matching FAQ:** How do I reset my password?

Keyword search depends on shared vocabulary, whereas semantic search can identify related meanings even when different words are used.

## Project Structure

```
Smart-FAQ-Search/
├── Smart_FAQ_Search.ipynb
├── search.py
├── faqs.json
├── requirements.txt
├── screenshot.png
├── .gitignore
└── README.md
```

## File Description

- `Smart_FAQ_Search.ipynb` – Complete notebook with step-by-step implementation, explanations and testing.
- `search.py` – Standalone Python script for interactive FAQ search.
- `faqs.json` – Sample dataset containing 15 FAQ questions and answers.
- `requirements.txt` – Required external Python libraries.
- `screenshot.png` – Sample project output.
- `.gitignore` – Excludes unnecessary files from version control.
- `README.md` – Project documentation.

## How to Run the Project

### Step 1: Download the repository

Download or clone this GitHub repository.

### Step 2: Install the required libraries

```bash
pip install -r requirements.txt
```

### Step 3: Run the Python script

```bash
python search.py
```

### Step 4: Enter a question

The system displays the top three matching FAQs using both keyword search and semantic search, along with their answers and similarity scores.

Type `exit` to terminate the program.

An internet connection is required for the initial pretrained model download. No API key is required.

## Output Screenshot

![Smart FAQ Search Output](screenshot.png)

## Learning Outcomes

- Understanding sentence embeddings and semantic search.
- Working with pretrained SentenceTransformer models.
- Understanding TF-IDF vectorization and sparse matrices.
- Calculating cosine similarity.
- Ranking search results using NumPy.
- Comparing keyword-based and meaning-based information retrieval.
- Building an interactive AI-powered search system.

## Limitations

- The project uses a small sample dataset of 15 FAQs.
- The system retrieves existing answers rather than generating new answers.
- The system returns the highest-ranked matches even when their similarity scores are low.
- The sample FAQ answers are illustrative and do not represent verified internship policies.

## Conclusion

This project demonstrates how sentence embeddings enable meaning-based information retrieval and how semantic search can overcome some limitations of traditional keyword search.

## Author

**S Rithigha Shri**

VIT Vellore

Generative AI Internship – InternJourneys
