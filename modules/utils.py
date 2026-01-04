import logging
import sys
import os
from datetime import datetime

def setup_logging():
    """Configures a basic logger."""
    logging.basicConfig(
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S",
        handlers=[logging.StreamHandler(sys.stdout)]
    )
    return logging.getLogger("Pipeline")

logger = setup_logging()

def read_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def append_to_markdown(markdown_path, header, content):
    """Appends the summary to the master markdown file."""
    mode = 'a' if os.path.exists(markdown_path) else 'w'
    with open(markdown_path, mode, encoding='utf-8') as f:
        f.write(f"\n\n# {header}\n\n")
        f.write(content)
        f.write("\n\n---\n")
