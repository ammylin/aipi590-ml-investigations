"""Execute one notebook with its own directory as the working directory."""
from pathlib import Path
import sys
import nbformat
from nbclient import NotebookClient

path = Path(sys.argv[1]).resolve()
notebook = nbformat.read(path, as_version=4)
NotebookClient(notebook, timeout=180, kernel_name='python3',
               resources={'metadata': {'path': str(path.parent)}}).execute()
print(f'Executed {path.name}: {sum(c.cell_type == "code" for c in notebook.cells)} code cells.')
