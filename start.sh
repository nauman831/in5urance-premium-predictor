#!/bin/sh

# Start FastAPI in background
echo "Starting FastAPI..."
uvicorn app:app --host 0.0.0.0 --port 8000 &

# Start Streamlit in foreground
echo "Starting Streamlit..."
streamlit run streamLit_ui.py --server.port 8501 --server.address 0.0.0.0