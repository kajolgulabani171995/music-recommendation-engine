# Music Recommendation Engine

A semantic music recommendation engine that uses vector embeddings and Claude AI to find songs matching any mood, style, or vibe you describe.

No keyword matching. Pure semantic understanding.

## How it works

1. Each song is embedded into a 48-dimension semantic vector by Claude — scoring dimensions like energy, sadness, danceability, tempo, genre, and mood
2. Your query is embedded the same way
3. Cosine similarity finds the closest matching songs
4. Claude explains why each song matches your request

## Demo
```
Query: dark moody hip-hop with introspective lyrics

╭───────────────────────────┬──────────────────┬──────────────────┬────────╮
│ Song                      │ Artist           │ Genre            │ Match  │
├───────────────────────────┼──────────────────┼──────────────────┼────────┤
│ Pursuit of Happiness      │ Kid Cudi         │ Alternative hip  │  95%   │
│ Rockstar                  │ Post Malone      │ Hip-hop          │  93%   │
│ Astronaut in the Ocean    │ Masked Wolf      │ Hip-hop          │  92%   │
│ Sign O the Times          │ Prince           │ R&B              │  91%   │
│ SICKO MODE                │ Travis Scott     │ Hip-hop          │  89%   │
╰───────────────────────────┴──────────────────┴──────────────────┴────────╯
```

## Setup
```bash
git clone https://github.com/kajolgulabani171995/music-recommendation-engine.git
cd music-recommendation-engine
python3 -m venv venv
source venv/bin/activate
pip install anthropic python-dotenv rich numpy
```

Create a `.env` file:
```
ANTHROPIC_API_KEY=your-api-key-here
```

## Run
```bash
python3 run.py
```

First run embeds all 98 songs and saves to `index.json` — takes about 2 minutes.
Subsequent runs load from cache and respond instantly.

## Built-in queries

- upbeat songs for working out with high energy and driving beat
- sad emotional ballads about heartbreak and lost love
- funky danceable tracks with groove and brass
- dark moody hip-hop with introspective lyrics
- 80s nostalgic synth driven pop

## Custom queries

Edit the `queries` list in `run.py` to search for anything:
```python
queries = [
    "jazz influenced late night chill music",
    "aggressive workout metal with fast tempo",
    "romantic songs for a candlelit dinner",
]
```

## Project structure
```
music-recommendation-engine/
├── embedder.py    # Claude-powered semantic embedding + cosine similarity
├── datastore.py   # In-memory vector store with save/load
├── rag.py         # Song catalog (98 songs) + recommendation logic
├── run.py         # CLI runner with rich terminal UI
└── .env           # API key (not committed)
```

## Tech stack

- Python 3.12
- Anthropic API (claude-haiku-4-5)
- NumPy (vector math)
- Rich (terminal UI)
- Custom vector embedding pipeline (no external ML libraries)