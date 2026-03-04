from abc import ABC, abstractmethod
from typing import TypeVar, List, Generic

T = TypeVar("T")
class BaseRepository(ABC,Generic[T]):

    @abstractmethod
    def add(self, entity: T) -> T:
        pass

    @abstractmethod
    def get_by_id(self, entity_id: int | str) -> T | None:
        pass

    @abstractmethod
    def get_all(self) -> List[T]:
        pass

    @abstractmethod
    def update(self, entity: T) -> T:
        pass

    @abstractmethod
    def delete(self, entity_id: int | str) -> bool:
        pass
