#!/bin/sh
# startup.sh

# Run the index builder
python build_index.py

# Start the Uvicorn server
uvicorn app.main:app --host 0.0.0.0 --port 8000
