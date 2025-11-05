# Contributing to AEC-Agent-MCP

We welcome contributions to AEC-Agent-MCP! Please follow these guidelines to ensure a smooth development process.

## Development Setup

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/AEC-Agent-MCP.git
    cd AEC-Agent-MCP
    ```

2.  **Create a virtual environment:**

    We recommend using a virtual environment to manage your dependencies.

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\\Scripts\\activate`
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    pip install pytest
    ```

4.  **Set up your `.env` file:**

    Copy the `.env.example` file to `.env` and add your OpenAI API key.

    ```bash
    cp .env.example .env
    ```

## Testing Strategy

We have a comprehensive test suite that includes both unit and integration tests.

### Running Tests

To run the tests, use the `pytest` command from the root of the project:

```bash
python -m pytest
```

### Writing Tests

-   **Unit Tests**: Unit tests for new functionality should be added to the `tests/` directory. Use mocking to isolate dependencies.
-   **Integration Tests**: Integration tests for the API endpoints should be added to `tests/test_api.py`.

## Security Scan

We use the `safety` library to scan for dependency vulnerabilities.

### Running a Security Scan

To run a security scan, use the following command:

```bash
safety check -r requirements.txt
```

Please ensure that the security scan passes before submitting a pull request.
