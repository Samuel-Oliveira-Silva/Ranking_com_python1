🏅 Sistema de Avaliação de Saltos — Python
📘 Descrição do Projeto

Este programa em Python tem como objetivo calcular a média dos saltos de atletas em uma competição, desconsiderando o maior e o menor salto de cada participante.
Ao final, o sistema determina quem foi o vencedor, exibindo o nome do atleta e a média dos seus três saltos válidos.

⚙️ Funcionalidades

Solicita o nome e os 5 saltos de cada atleta;

Garante que os valores inseridos sejam números positivos e válidos;

Calcula a média dos 3 melhores saltos (eliminando o maior e o menor valor);

Identifica e exibe o vencedor da competição com a melhor média.

🧮 Lógica Principal

O cálculo da média segue esta fórmula:

Média = (soma dos 5 saltos - maior salto - menor salto) / 3


Isso garante uma avaliação mais justa, eliminando extremos.

🧠 Estrutura do Código
Função calcular_media(saltos)

Recebe uma lista com 5 saltos.

Encontra o maior e o menor valor.

Retorna a média dos três saltos intermediários.

Laço Principal

Executa o processo para 3 atletas.

Coleta os saltos de cada um com validação de entrada.

Calcula a média usando a função calcular_media.

Define o atleta vencedor com base na maior média.

💻 Exemplo de Execução
Atleta 1
Nome do atleta: João
Digite o salto 1 (use ponto se for decimal):
6.5
Digite o salto 2 (use ponto se for decimal):
6.7
Digite o salto 3 (use ponto se for decimal):
6.3
Digite o salto 4 (use ponto se for decimal):
6.8
Digite o salto 5 (use ponto se for decimal):
6.4
Média dos 3 melhores saltos de João : 6.4666666667 m

 O vencedor foi João com média de 6.4666666667 m.

🧩 Tecnologias Utilizadas

🐍 Python 3.10+

Nenhuma biblioteca externa é necessária (apenas funções nativas)

🚀 Como Executar o Projeto

Baixe ou clone o repositório:

git clone https://github.com/seu-usuario/sistema-saltos.git


Entre na pasta do projeto:

cd sistema-saltos


Execute o código:

python main.py

👥 Autores

Samuel de Oliveira da Silva — RM: 566244