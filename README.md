# Desafio Sistema Bancário

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)

Programa em Python que simula um caixa eletrônico simples no terminal.
Desafio proposto no Bootcamp DIO - Santander - BackEnd com Python

## Funcionalidades

- Depósito de valores
- Saque com limite diário e limite por transação
- Visualização de extrato com histórico de movimentações
- Conversão de entrada com vírgula ou ponto
- Limpeza de tela entre operações para melhorar a experiência

## Regras do sistema

- Saques têm limite de R$ 500,00 por operação
- São permitidos até 3 saques por execução do programa
- Valores inválidos não são aceitos
- O extrato mostra todas as transações realizadas

## Requisitos

- Python 3.x

## Como executar

1. Abra o terminal.
2. Navegue até a pasta do projeto:
   ```bash
   cd /caminho/
   ```
3. Execute o script:
   ```bash
   python desafio_sistema_banco.py
   ```

## Como usar

- Escolha a operação desejada digitando `D`, `S`, `E` ou `Q`.
- Para depósito, informe o valor e pressione Enter.
- Para saque, informe o valor e pressione Enter.
- Para extrato, visualize o histórico e o saldo atual.
- Para sair, escolha `Q`.

## Notas

- O comando de limpar tela funciona automaticamente no Windows, Linux e macOS.
- No menu é aceito digitar em minúscula também.
- O programa aceita valores com vírgula ou ponto, por exemplo `1000,50` ou `1000.50`.
- Se o usuário digitar um texto ao invés de valores numéricos o programa avisa, mas não gera um erro interrompendo a execução.
