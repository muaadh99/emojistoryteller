from dataclasses import dataclass
from typing import List


@dataclass
class TranslationRule:
    pattern: List[str]
    templates: List[str]