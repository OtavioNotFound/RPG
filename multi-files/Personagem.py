class Personagem(object):
    def __init__(self, nome: str, vidaMaxima: int, vida: float):
        self.nome: str = nome;
        self._vidaMax: int = vidaMaxima if vidaMaxima > 0 else 1;
        self._vida: float = min(max(0.0, vida), float(self._vidaMax));

    def status(self) -> str:
        return f"{self.nome} tem {self._vida}/{self._vidaMax} de vida.";

    def receberDano(self, dano: int) -> None:
        self._vida -= dano;
        if self._vida < 0: self._vida = 0;

    @property
    def vida(self) -> float:
        return self._vida;

    @property
    def vidaMax(self) -> int:
        return self._vidaMax;