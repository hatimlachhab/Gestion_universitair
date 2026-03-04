from abc import ABC,abstractmethod
from typing import Any, List,Type, TypeVar

T = TypeVar('T')

class Entity(ABC):

    @abstractmethod
    def to_dict(self) -> dict[str,Any]:
        pass

    @classmethod
    @abstractmethod
    def from_dict(cls, data: dict[str,Any]) -> 'Entity':
        pass

    @staticmethod
    def _build_object(obj_data: Any, target_class: Type[T]) -> T:
        if isinstance(obj_data, target_class):
            return obj_data
        elif isinstance(obj_data, dict):
            if not hasattr(target_class, "from_dict"):
                raise TypeError(f"{target_class.__name__} n'a pas de méthode from_dict")
            return target_class.from_dict(obj_data)
        else:
            raise ValueError(
                f"Données invalides pour {target_class.__name__}: "
                f"attendu dict ou {target_class.__name__}, reçu {type(obj_data)}"
            )
    
    @abstractmethod
    def validate(self) -> List[str]:
        pass

    @abstractmethod
    def __str__(self) -> str:
        pass
