import requests
import csv
from collections import Counter
from datetime import datetime, timedelta

# Configurações
API_URL = "https://loteriascaixa-api.herokuapp.com/api/megasena"
CONCURSO_INICIAL = 2000  # Ajuste conforme necessário
CONCURSO_FINAL = 2670    # Último concurso disponível (ajuste conforme necessário)

# Data limite: últimos 5 anos
data_limite = datetime.now() - timedelta(days=5*365)

def buscar_resultados():
    response = requests.get(API_URL)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Erro {response.status_code}: {response.text}")
        return []

def analisar_resultados():
    resultados = buscar_resultados()
    contador = Counter()
    concursos_filtrados = []

    for concurso in resultados:
        try:
            data_concurso = datetime.strptime(concurso['data'], "%d/%m/%Y")
            if data_concurso >= data_limite:
                numeros = concurso['dezenas']
                contador.update(map(int, numeros))
                concursos_filtrados.append({
                    "concurso": concurso.get('concurso', ''),
                    "data": data_concurso.strftime("%d/%m/%Y"),
                    "numeros": ",".join(map(str, numeros))
                })
        except Exception as e:
            print(f"Erro ao processar concurso: {concurso} - {e}")

    with open("megasena_ultimos_5_anos.csv", "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=["concurso", "data", "numeros"])
        writer.writeheader()
        writer.writerows(concursos_filtrados)

        csvfile.write("\n")
        csvfile.write(f"Total de sorteios considerados: {len(concursos_filtrados)}\n")
        csvfile.write("Números mais sorteados nos últimos 5 anos:\n")
        top6 = contador.most_common(6)
        csvfile.write(",".join(str(numero) for numero, _ in top6) + "\n")
        csvfile.write(",".join(f"{numero} ({freq})" for numero, freq in top6) + "\n")

    mais_sorteados = contador.most_common(6)
    return mais_sorteados

if __name__ == "__main__":
    top6 = analisar_resultados()
    print("Os 6 números mais sorteados nos últimos 5 anos:")
    for numero, freq in top6:
        print(f"Número {numero} apareceu {freq} vezes")