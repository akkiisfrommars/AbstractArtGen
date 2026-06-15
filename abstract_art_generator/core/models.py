from dataclasses import dataclass, field
from typing import Dict, Any, List

@dataclass
class GenerationParameters:
    num_shapes: int = field(default_factory=lambda: random.randint(5, 20))
    shape_types: List[str] = field(default_factory=lambda: ['rectangle', 'ellipse', 'line'])
    max_size: int = 128
    line_width: int = 1

    def to_dict(self) -> Dict[str, Any]:
        return self.asdict()

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'GenerationParameters':
        return cls(**data)
