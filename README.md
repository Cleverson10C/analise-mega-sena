# 📈 Análise de Resultados da Mega-Sena

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CSV](https://img.shields.io/badge/CSV-527866?style=for-the-badge)

## 📋 Sobre o projeto

A **Análise de Resultados da Mega-Sena** é um exercício de tratamento de dados históricos que reúne concursos recentes e conta a frequência das dezenas sorteadas.

### Como funciona na prática

1. O script consulta uma fonte externa de resultados e filtra os concursos pela data, considerando aproximadamente os cinco anos anteriores à execução.
2. O CSV contém o identificador, a data e as dezenas de cada concurso, além de um resumo com a quantidade de sorteios e as seis dezenas mais frequentes.

### Como o projeto é construído

A biblioteca Requests consulta a API e o `Counter` da biblioteca padrão calcula as frequências observadas.

## ✨ Funcionalidades

- Busca os resultados da Mega-Sena por meio da API pública.
- Filtra os concursos dos últimos 5 anos.
- Gera o arquivo CSV `megasena_ultimos_5_anos.csv`.
- Exibe os 6 números mais sorteados.

## 🗂️ Estrutura do projeto

```text
analise-mega-sena/
├── mega_sena.py                 # Consulta dos resultados, filtragem por data e contagem das dezenas
├── megasena_ultimos_5_anos.csv  # Relatório CSV gerado pelo script
├── requirements.txt             # Dependências da análise
└── README.md                    # Documentação do projeto
```

## 📦 Requisitos

- Python 3.8 ou superior
- Dependências listadas em `requirements.txt`

## ⚙️ Instalação

```bash
python -m pip install -r requirements.txt
```

## 🚀 Como executar

```bash
python mega_sena.py
```

## Arquivos gerados

Ao executar o script, será criado o arquivo:

- `megasena_ultimos_5_anos.csv`

## Observação

O script utiliza a API da Loterias Caixa e pode precisar ajustes caso a estrutura da API ou o período desejado seja alterado.

## 👨‍💻 Desenvolvedor

**Cleverson dos Passos**

[![GitHub](https://img.shields.io/badge/GitHub-Cleverson10C-24292F?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Cleverson10C)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-www.cleversondev.com.br-0F766E?style=for-the-badge)](https://www.cleversondev.com.br/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Cleverson%20dos%20Passos-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/cleverson-dos-passos/)
