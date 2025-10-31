# 🏥 Sistema de Triagem de Hospital

Este é um projeto simples que simula a recepção de uma emergência hospitalar.  
O objetivo é organizar a fila de pacientes, decidindo quem deve ser atendido primeiro com base na gravidade do caso, seguindo o **Protocolo de Manchester**.

---

## O que o programa faz?

Quando um paciente chega, o sistema ajuda a classificá-lo por cor, assim como nos hospitais de verdade:

1. **Cadastrar Paciente**: Digite o nome do paciente.  
2. **Fazer Perguntas**: O sistema faz perguntas de "Sim" ou "Não" (ex: *"O paciente está respirando?"*).  
3. **Dar uma Cor**: Com base nas respostas, o paciente recebe uma cor que indica a urgência.  
4. **Organizar a Fila**: O paciente entra na fila correspondente à sua cor.  
5. **Chamar para Atender**: Quando um médico fica livre, o sistema chama o paciente mais urgente disponível.  

---

## Funcionalidades

- **Cadastro de Pacientes**: Adiciona novas pessoas na fila.  
- **Classificação de Risco**: Define a gravidade usando 5 cores:  
  - 🔴 **Vermelho**: Emergência (risco de vida, atendimento imediato)  
  - 🟠 **Laranja**: Muito Urgente  
  - 🟡 **Amarelo**: Urgente  
  - 🟢 **Verde**: Pouco Urgente  
  - 🔵 **Azul**: Não Urgente (pode esperar mais)  
- **Filas de Prioridade**: Uma fila separada para cada cor.  
- **Chamada por Prioridade**: Sempre chama primeiro os casos mais graves.  
- **Visualização das Filas**: Permite verificar o tamanho de cada fila.  

---

## ⚙️ Como o sistema "pensa"?

O programa utiliza uma **Árvore de Decisão**, semelhante a um fluxograma de perguntas.

Exemplo simplificado:
O paciente está respirando?
|
+-- [Não] -> 🔴 Vermelho (Emergência!)
|
+-- [Sim] -> Está consciente?
           |
           +-- [Não] -> 🟠 Laranja
           |
           +-- [Sim] -> Está com dor intensa?
                      |
                      +-- [Não] -> (Faz mais perguntas...)
                      |
                      +-- [Sim] -> 🟡 Amarelo

Após a classificação, o paciente é colocado na fila da sua cor.  
Na hora de chamar, o sistema verifica as filas em ordem de prioridade: **Vermelho → Laranja → Amarelo → Verde → Azul**.

---

## Como Usar o Programa

Ao executar o programa, o menu exibido será:
==== Sistema de Triagem Manchester =====

1 - Cadastrar Paciente
2 - Chamar Paciente
3 - Mostrar status das filas
0 - Sair
Escolha:

- **Opção 1**: Cadastrar paciente e responder às perguntas (S/N).  
- **Opção 2**: Chamar o próximo paciente, sempre priorizando os mais graves.  
- **Opção 3**: Mostrar o status atual das filas.  
- **Opção 0**: Encerrar o programa.  

---

## Observações

- Este projeto é uma **simulação educacional** e não substitui sistemas médicos reais.  
- Pode ser expandido para incluir mais perguntas, relatórios ou integração com banco de dados.  

---

👨‍💻 Desenvolvido para fins de estudo e prática em lógica de programação.


