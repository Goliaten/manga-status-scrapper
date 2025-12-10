from abc import ABC, abstractmethod
from typing import Any, Tuple, TypeVarTuple, Unpack

from source.DB import BaseDBManager
from source.data_classes import ScrapingInstance


class BasicScrapper(ABC):
    Ts = TypeVarTuple("Ts")

    @abstractmethod
    def scrape(self, url: str) -> Tuple[bool, str, Unpack[Ts]]:
        raise NotImplementedError

    @abstractmethod
    def upsert_data(
        self, db_manager: BaseDBManager, scraping_instance: ScrapingInstance, data: Any
    ) -> Any:
        raise NotImplementedError
