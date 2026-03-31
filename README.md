# Introdução ao Processamento de Linguagem Natural (PLN/NLP)

Este repositório contém a solução para um exercício prático de introdução ao Processamento de Linguagem Natural. O objetivo central é demonstrar o uso de bibliotecas consagradas (`NLTK` e `spaCy`) para a análise de um texto literário em português.

## 📌 Sobre o Projeto

O programa processa um trecho de **"Memórias Póstumas de Brás Cubas"**, obra de Machado de Assis em domínio público. A aplicação realiza três tarefas principais do pipeline tradicional de PLN:

1. **Tokenização por Sentenças (NLTK):** Divisão do texto em frases independentes.
2. **Tokenização por Palavras (NLTK):** Quebra do texto em sua granulidade mínima (palavras e pontuações).
3. **Análise de POS Tags (spaCy):** Identificação inteligente das classes gramaticais das palavras em contexto (ex: Substantivos, Verbos, Pronomes, etc).

## 🚀 Como Configurar e Rodar o Projeto

Siga as instruções abaixo para executar o código na sua máquina local (exemplos para Windows).

### 1. Clonar este repositório
```bash
git clone https://github.com/Renato-Cruz-Jr/nlp-introduction-exercise.git
cd exercicio_introduction
```

### 2. Criar e ativar o ambiente virtual (Recomendado)
```bash
# Cria a pasta 'env' contendo o ambiente python isolado
python -m venv env

# Ativa o ambiente no Windows (PowerShell)
.\env\Scripts\Activate.ps1
```

### 3. Instalar as dependências
Com o ambiente ativado, instale as bibliotecas base:
```bash
pip install -r requirements.txt
```
E instale o modelo pré-treinado do spaCy em português:
```bash
python -m spacy download pt_core_news_sm
```

### 4. Executar o código
```bash
python solucao_pc4.py
```

## 🧠 Metodologia e Resultados Analisados

* **Tokenização NLTK:** Destaca a diferença entre dividir o texto por bloco de ideias (`sentenças = 18 tokens`) versus dividir por elementos de vocabulário e sintaxe (`palavras = 448 tokens`).
* **spaCy (Part-of-Speech):** Utilizou o modelo `pt_core_news_sm` para ler a primeira frase. Como exigência do exercício, o script mapeia, traduz e exibe 5 classes gramaticais diferentes automaticamente.

## 🛠️ Tecnologias Utilizadas
* [Python 3.x](https://www.python.org/)
* [NLTK (Natural Language Toolkit)](https://www.nltk.org/)
* [spaCy](https://spacy.io/)

---
Desenvolvido como atividade acadêmica para a disciplina de Processamento de Linguagem Natural.