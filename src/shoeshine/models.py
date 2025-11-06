from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class TestCase:
    input: str
    expected: str


@dataclass
class Replacement:
    key: str
    value: str
    timestamp: Optional[str] = None
    tags: List[str] = field(default_factory=list)
