#!/bin/bash

# Check if .env file exists, and if not, copy it from .env.example
if [ ! -f .env ]; then
    echo "Creating .env file from .env.example..."
    cp .env.example .env
fi

# Check if OPENAI_API_KEY is set in the .env file
if ! grep -q "OPENAI_API_KEY" .env; then
    echo "OPENAI_API_KEY is not set in the .env file."
    read -p "Please enter your OPENAI_API_KEY: " openai_api_key
    echo "OPENAI_API_KEY=$openai_api_key" >> .env
fi

# Build and run the docker-compose services
docker-compose up --build -d
