# LLM experiments

LangChain retrieval and LLM notebooks plus a book scraper.

## Setup

Requires Python 3.10 or newer.

```bash
git clone https://github.com/Rsign1279/llm-app.git
cd llm-app
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
jupyter notebook AI_LLM_Rahul.ipynb
jupyter notebook AI_test_notebook.ipynb
python LLMApp.py
```

## Notes

- Copy `.env.template` to `.env` and fill in the keys you need (`OPENAI_API_KEY`, `LANGCHAIN_API_KEY`, `HF_TOKEN`, `GROQ_TOKEN`).
- `AI_LLM_Rahul.ipynb` reads `leph206.pdf`, an NCERT Class 12 Physics chapter. It is not redistributed here: download it from https://ncert.nic.in/textbook.php and save it next to the notebook (or point the loader at any PDF).
- `AI_test_notebook.ipynb` reads `./Data/AIAYN.pdf`, the paper *Attention Is All You Need*. Download it from https://arxiv.org/pdf/1706.03762 and save it as `Data/AIAYN.pdf`.
- `LLMApp.py` is a scraper for https://books.toscrape.com that writes `books_data.csv`.
- `AI_test_notebook.ipynb` also expects a `speech.txt` text file; any text file works.

## Files

- `.env.template`
- `AI_LLM_Rahul.ipynb`
- `AI_test_notebook.ipynb`
- `LLMApp.py`
- `books_data.csv`
