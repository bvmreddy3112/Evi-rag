from dataclasses import dataclass
from pathlib import Path

@dataclass
class Document:
    document_id:str
    file_name:str
    file_hash:str
    domain:str
    source_path:str


