# Projeto RPG POO

Este repositório apresenta um sistema de jogo de RPG baseado em turnos, desenvolvido em Python para consolidar os quatro pilares da Programação Orientada a Objetos (POO): Encapsulamento, Herança, Polimorfismo e Abstração.

O projeto foi construído a partir de uma atividade acadêmica guiada, mas recebeu diversas implementações adicionais para tornar a experiência mais próxima de um software completo e interativo.

## Estrutura do Repositório

O projeto está dividido em duas pastas principais:

### `multi-files`

Contém a arquitetura modular do sistema, com cada classe e responsabilidade separada em seu próprio arquivo `.py`. Esta organização reflete as melhores práticas de desenvolvimento e manutenção de software.

### `single-file`

Contém a versão consolidada do projeto em um único arquivo executável. Esta versão foi gerada com auxílio de Inteligência Artificial para garantir a correta resolução de dependências e ordem de declaração das classes, facilitando a portabilidade e execução rápida.

## Uso de Inteligência Artificial

A Inteligência Artificial foi utilizada neste projeto com objetivos específicos de engenharia e documentação:

### Refatoração

* Para fundir os módulos independentes em um arquivo único funcional, tratando referências e dependências circulares.

### Documentação

* Para a elaboração deste arquivo README, garantindo uma comunicação clara sobre as funcionalidades do sistema.

## Diferenciais e Implementações Adicionais

Além dos requisitos solicitados na atividade original (como a criação das classes básicas e o sistema de duelo), foram adicionadas as seguintes funcionalidades:

### Sistema de Menu Interativo

* Implementação de uma interface de terminal com seleção de classes, inputs de usuário e limpeza automática de tela (OS Clear).

### Gerenciamento de Recursos Específicos

* A classe Arqueiro possui controle de munição (flechas), impedindo o ataque caso o recurso se esgote, adicionando uma camada de estratégia.

### Inimigos Temáticos

* Em vez de vilões genéricos, o jogo apresenta inimigos baseados em erros de programação, como Bug de Identação, SyntaxError e TypeError.

### Mecânica de Aleatoriedade

* Implementação de eventos aleatórios durante os turnos, como a chance do inimigo recuperar vida devido a uma "falha no código".

### Modo Administrador (Easter Egg)

* Inclusão de uma classe especial para testes com atributos máximos (referenciando o Aluno ROBSON).

### Tratamento de Fluxo

* Uso de funções para simular atrasos de processamento e melhorar a imersão do usuário durante o combate.

## Pilares de POO Implementados

### Encapsulamento

* Uso de atributos protegidos e propriedades para controle de vida e integridade dos dados dos personagens.

### Herança

* Estrutura hierárquica partindo de Personagem, passando por uma especialização em Player e chegando às classes finais (Guerreiro, Mago, Arqueiro).

### Polimorfismo

* O método de ataque é sobrescrito em cada classe para refletir comportamentos únicos (espada, fogo, flechas).

### Abstração

* Uso de classes abstratas (ABC) para definir o contrato das habilidades especiais, garantindo que qualquer nova habilidade implemente obrigatoriamente o método de uso.
