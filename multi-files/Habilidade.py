from abc import ABC, abstractmethod;

class Habilidade(ABC):
    @abstractmethod
    def usar(self, usuario, alvo) -> None:
        pass;