# Phrasal Verbs backend

FastAPI server for the tutor chat and gap-fill exercises.

## Setup

You need Python 3.11 or later, an OpenAI API key, a MongoDB database, and the
Firebase project that the client signs in with.

1. Install the packages:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` (skip this if you already have a `.env`) and
   fill in `OPENAI_API_KEY` and `MONGO_URI`.

3. In the Firebase console, open Project settings > Service accounts, generate a
   new private key, and save it in this folder as `serviceAccountKey.json`.

4. From this folder, start the server:

   ```sh
   uvicorn app.main:app --reload
   ```

The client expects the server at `http://127.0.0.1:8000`, and the server accepts
the client from `http://localhost:5173`.

`.env` and `serviceAccountKey.json` are ignored by git. Keep them that way: this
repository is public.
