try:
    import chromadb
    print(f"ChromaDB imported successfully. Version: {chromadb.__version__}")
except ImportError as e:
    print(f"ImportError: {e}")
except Exception as e:
    print(f"Error: {e}")

try:
    import sqlite3
    print(f"Sqlite3 version: {sqlite3.sqlite_version}")
except Exception as e:
    print(f"Sqlite3 error: {e}")
