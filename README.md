# Pulmonologist Persona QA App

This project generates pulmonologist personas using real-world distribution data (CMS, HRSA, NPPES, Medscape, etc.) and simulates how different physician types answer COPD-related questions.

It provides:
- *Distributions Extractor*: pulls data from public sources and builds distribution templates.
- *Persona Generator*: creates 20 personas from distributions.
- *FastAPI App*: queries OpenAI with personas and evaluates persona alignment using BERTScore + LLM-as-a-judge.
- *Batch Runner*: reads data/questions.json and writes persona responses to data/output.json.

---

## Project Structure


src/
  distributions_extractor/   # Builds distributions
  persona_generator/         # Generates personas
  app/                       # FastAPI app (routes, utils, evals)
  data/                      # Input/output data
    questions.json
    output.json


---

##  Setup

1. Clone repo
2. Install requirements:
   bash
   pip install -r requirements.txt
   
3. Export API key:
   bash
   export OPENAI_API_KEY='your api key here'

   

---

##  Run Locally

1. Generate personas:
   bash
   python src/persona_generator/main.py
   

   This writes personas.json at project root.

2. Prepare questions file at src/data/questions.json, for example:
   json
   [
     {
       "id": 1,
       "text": "What is your typical first-line therapy for newly diagnosed moderate COPD?"
     }
   ]
   

3. Run FastAPI app:
   bash
   uvicorn src.app.main:app --reload --port 8000 --app-dir src
   

   On startup, it will:
   - Read src/data/questions.json
   - Query all personas
   - Write results to src/data/output.json

   Visit interactive docs at: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

4. Example single query:
   bash
   curl -X POST http://127.0.0.1:8000/api/v1/query      -H "Content-Type: application/json"      -d '{"question": "How often do you refer patients to pulmonary rehab?"}'
   

---

## Run with Docker

1. Build image:
   bash
   docker build -t pulmonologist-qa .
   

2. Run container:
   bash
   docker run -p 8000:8000 -e OPENAI_API_KEY=your_api_key pulmonologist-qa
   

3. The app will:
   - Auto-run batch (questions.json → output.json)
   - Expose FastAPI at [http://localhost:8000/docs](http://localhost:8000/docs)

---

##  Evaluation

Responses are validated with:
- *OpenAI Judge*: LLM checks persona alignment
- *BERTScore*: semantic similarity between persona traits and answers
- Extendable with other metrics (ROUGE, BLEU, sentence-transformers cosine sim)

See src/app/evals/llm_as_a_judge.py.

### Running Tests

To run the test suite with detailed output, use:

bash
pytest -v


### Pytest Results

bash
============================= test session starts =============================


============================== 20 passed in xx sec ============================
