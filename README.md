# Mega Sena Projeto

Este projeto consulta a API da Mega-Sena e gera um arquivo CSV com os resultados dos últimos 5 anos, além de identificar os números mais sorteados.

## Funcionalidades

- Busca os resultados da Mega-Sena por meio da API pública.
- Filtra os concursos dos últimos 5 anos.
- Gera o arquivo CSV `megasena_ultimos_5_anos.csv`.
- Exibe os 6 números mais sorteados.

## Requisitos

- Python 3.8 ou superior
- Dependências listadas em `requirements.txt`

## Instalação

```bash
python -m pip install -r requirements.txt
```

## Execução

```bash
python mega_sena.py
```

## Arquivos gerados

Ao executar o script, será criado o arquivo:

- `megasena_ultimos_5_anos.csv`

## Observação

O script utiliza a API da Loterias Caixa e pode precisar ajustes caso a estrutura da API ou o período desejado seja alterado.
