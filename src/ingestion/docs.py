from dataclasses import dataclass
from pathlib import Path

@dataclass
class docs:
    doc_id:str
    f_name:str
    f_hash:str
    domain:str
    source_path:str


