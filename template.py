import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="[%(asctime)s]: %(message)s")

list_of_files = [
    "README.md",
    ".env.example",
    "pyproject.toml",
    "requirements.txt",
    # Auth layer
    "auth/__init__.py",
    "auth/models.py",
    "auth/auth_service.py",
    "auth/middleware.py",
    # Schema registry
    "schema_registry/__init__.py",
    "schema_registry/schema_loader.py",
    "schema_registry/schema_descriptions.yaml",
    "schema_registry/embeddings_store.py",
    "schema_registry/policy.yaml",
    # MCP server
    "mcp_server/__init__.py",
    "mcp_server/server.py",
    "mcp_server/tools_read.py",
    "mcp_server/tools_write.py",
    "mcp_server/db_connections.py",
    "mcp_server/sql_guard.py",
    "mcp_server/audit_log.py",
    # Agents
    "agents/__init__.py",
    "agents/orchestrator_agent.py",
    "agents/sql_generator_agent.py",
    "agents/update_generator_agent.py",
    "agents/validator.py",
    "agents/synthesizer_agent.py",
    "agents/mcp_client.py",
    # Confirmation gate
    "confirmation/__init__.py",
    "confirmation/confirmation_gate.py",
    # Application & UI
    "app/__init__.py",
    "app/main.py",
    "app/chat_session.py",
    "app/ui/__init__.py",
    # Notebooks
    "notebooks/01_schema_ingestion_experiments.ipynb",
    "notebooks/02_sql_generation_eval.ipynb",
    "notebooks/03_end_to_end_walkthrough.ipynb",
    # Tests
    "tests/__init__.py",
    "tests/test_sql_guard.py",
    "tests/test_role_permissions.py",
    "tests/test_extreme_update_classification.py",
    "tests/test_end_to_end_flows.py",
]


def create_project_structure(files: list[str]) -> None:
    for filepath_str in files:
        filepath = Path(filepath_str)

        if filepath.parent != Path("."):
            filepath.parent.mkdir(parents=True, exist_ok=True)
            logging.info(f"Ensured directory exists: {filepath.parent}")

        if not filepath.exists():
            filepath.touch()
            logging.info(f"Created empty file: {filepath}")
        else:
            logging.info(f"Skipped existing file: {filepath}")


if __name__ == "__main__":
    create_project_structure(list_of_files)
