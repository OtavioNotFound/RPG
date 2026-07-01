import time;
import random;
import os;
import sys;
from abc import ABC, abstractmethod;

# USEI IA PRA JUNTAR O MEU PROJETO DE VARIOS ARQUIVOS NESSE ÚNICO CÓDIGO 

# --- CLASSE BASE Personagem ---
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

# --- CLASSE Player ---
class Player(Personagem):
    def __init__(self, nome: str, vidaMax: int, vida: float):
        super().__init__(nome, vidaMax, vida);
    
    def estaVivo(self) -> bool:
        return self._vida > 0;

    def curar(self, quantidade: int) -> None:
        self._vida += quantidade;
        if self._vida > self._vidaMax:
            self._vida = self._vidaMax;

# --- CLASSE Inimigo ---
class Inimigo(Personagem):
    def __init__(self, nome: str, vidaMax: int, vida: float, forca: int):
        super().__init__(nome, vidaMax, vida);
        self.forca = forca;
        
    def atacar(self, alvo) -> None:
        print(f"{self.nome} atacou");
        alvo.receberDano(self.forca);

    def estaVivo(self) -> bool:
        return self._vida > 0;

# --- CLASSES DE CLASSES DE PERSONAGENS (Guerreiro, Mago, Arqueiro) ---
class Guerreiro(Player):
    def __init__(self, nome: str, vidaMax: int, vida: float, forca: int):
        super().__init__(nome, vidaMax, vida);
        self.forca = forca;
    def atacar(self, alvo) -> None:
        print(f"{self.nome} acertou com a espada");
        alvo.receberDano(self.forca);

class Mago(Player):
    def __init__(self, nome: str, vidaMax: int, vida: float, mana: int):
        super().__init__(nome, vidaMax, vida);
        self.mana = mana;
    def atacar(self, alvo) -> None:
        print(f"{self.nome} lançou uma bola de fogo");
        alvo.receberDano(30);

class Arqueiro(Player):
    def __init__(self, nome: str, vidaMax: int, vida: float, flechas: int):
        super().__init__(nome, vidaMax, vida);
        self.flechas = flechas;
    def atacar(self, alvo) -> None:
        if self.flechas > 0:
            print(f"{self.nome} atirou no inimigo");
            self.flechas -= 1;
            alvo.receberDano(20);
        else:
            print(f"{self.nome} tá sem flecha");

# --- SISTEMA DE HABILIDADES ---
class Habilidade(ABC):
    @abstractmethod
    def usar(self, usuario, alvo) -> None:
        pass;

class cura(Habilidade):
    def usar(self, usuario, alvo) -> None:
        print(f"{usuario.nome} usa Cura Divina!");
        usuario.curar(30);

class ataqueVenenoso(Habilidade):
    def usar(self, usuario, alvo) -> None:
        print(f"{usuario.nome} usa um Golpe Venenoso em {alvo.nome}!");
        alvo.receberDano(15);

# --- FUNÇÕES AUXILIARES E MAIN ---
def limpar() -> None:
    os.system('cls' if os.name == 'nt' else 'clear');

def simulandoLentidaoDoPython() -> None:
    for i in range(3):
        print("." * (i + 1));
        time.sleep(2);

def main():
    limpar();
    print("----------------------    RPG    ----------------------");

    nome = input("Qual o nome do seu personagem? ");
    
    print("\nEscolha sua classe:");
    print("1. Guerreiro");
    print("2. Mago");
    print("3. Arqueiro");
    print("4. Aluno ROBSON (ADM)");
    
    classe = input("> ");

    # Polimorfismo e Gambiarra
    if classe == "1":
        heroi = Guerreiro(nome, 150, 150, 30);
        especial = cura();
    elif classe == "2":
        heroi = Mago(nome, 80, 80, 100);
        especial = ataqueVenenoso();
    elif classe == "3":
        heroi = Arqueiro(nome, 110, 110, 10);
        especial = cura();
    elif classe == "4":
        heroi = Guerreiro("ROBSON", sys.maxsize-1, sys.maxsize-1, sys.maxsize-1);
        especial = ataqueVenenoso();
        print("\n[SISTEMA] VOCÊ SE TORNOU O ROBSON. O JOGO PERDEU O SENTIDO.");
    else:
        print("\nDigitou errado... vou te dar o Guerreiro padrão porque o dev é preguiçoso.");
        heroi = Guerreiro(nome, 100, 100, 20);
        especial = cura();
        simulandoLentidaoDoPython();

    lista_inimigos = [
        Inimigo("Bug de Identação", 80, 80, 15),
        Inimigo("SyntaxError", 100, 100, 20),
        Inimigo("TypeError: 'NoneType'", 150, 150, 5),
        Inimigo("O Grande professor Robson", sys.maxsize, sys.maxsize, sys.maxsize)
    ];
    vilao = random.choice(lista_inimigos);

    print(f"\n{vilao.nome} apareceu no código");

    turno = 1;
    while heroi.estaVivo() and vilao.estaVivo():
        limpar();
        print(f"--- TURNO {turno} ---");
        print(heroi.status());
        print(vilao.status());
        print("-" * 30);

        print(f"O que {heroi.nome} vai fazer?");
        print("1. Atacar");
        print("2. Tentar Especial");
        print("3. Fugir");
        
        escolha = input("> ");

        if escolha == "1":
            heroi.atacar(vilao);
        elif escolha == "2":
            especial.usar(heroi, vilao);
        elif escolha == "3":
            print(f"{heroi.nome} fechou o VS Code e foi dormir.");
            return;
        else:
            print(f"Input errado... {heroi.nome} travou igual o código lento.");

        if vilao.estaVivo():
            print(f"\n--- Turno do {vilao.nome} ---");
            time.sleep(1); # Espera pro jogador ler o que aconteceu, o codigo ainda não travou
            vilao.atacar(heroi);
            
            # Mecânica troll 
            if random.random() < 0.2: 
                print("\nVariável de vida do inimigo virou uma String do nada, ele recuperou 10 de vida.");
                vilao.curar(10) if hasattr(vilao, 'curar') else None; 
        input("\nAperte ENTER para o próximo turno: ");
        turno += 1;

    # Resultado
    limpar();
    if heroi.estaVivo():
        print("===============================");
        print(f"{heroi.nome} conseguiu compilar");
        print(f"O {vilao.nome} foi refatorado.");
        print("===============================");
    elif vilao == lista_inimigos[3]:
        print("===============================");
        print(f"TELA SECRETA");
        print(f"VOCÊ MORREU\nNUNCA GANHARÁ DE ROBSON");
        print("===============================");
    else:
        print("===============================");
        print(f"{heroi.nome} Trocou de linguagem.");
        print(f"O {vilao.nome} venceu."); # Tô sem criatividade pra o que colocar aqui
        print("===============================");

if __name__ == "__main__":
    main();