# BookingPredict

Sistema inteligente de previsão de cancelamento de reservas de hotéis, desenvolvido como MVP da disciplina de Engenharia de Sistemas de Software Inteligentes da pós-graduação em Engenharia de Software da PUC-Rio.

## Objetivo

O BookingPredict utiliza técnicas de Machine Learning para classificar reservas de hotéis quanto à possibilidade de cancelamento, auxiliando na tomada de decisão e no planejamento hoteleiro.

A aplicação recebe informações sobre uma reserva e retorna uma das seguintes classificações:

- Classe 0: Reserva sem previsão de cancelamento.
- Classe 1: Reserva com previsão de cancelamento.

## Tecnologias utilizadas

- Python
- Flask
- Flask-CORS
- Scikit-learn
- Pandas
- NumPy
- Joblib
- PyTest
- HTML
- CSS
- JavaScript
- Google Colab

## Dataset

O projeto utiliza o dataset Hotel Booking Demand, que contém informações históricas de reservas de dois hotéis em Portugal.

- Registros originais: 119.390
- Registros após preparação: 118.561
- Atributos preditores selecionados: 15
- Registros de treinamento: 94.299
- Registros de teste: 24.262

Fonte: https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-02-11

Artigo de referência: https://doi.org/10.1016/j.dib.2018.11.126

## Machine Learning

Durante o desenvolvimento, foram avaliados os seguintes algoritmos:

- K-Nearest Neighbors (KNN)
- Classification and Regression Tree (CART)
- Gaussian Naive Bayes
- Support Vector Machine (SVM)

Foram utilizadas técnicas de validação cruzada, normalização, padronização e otimização de hiperparâmetros.

O CART foi selecionado para a otimização por apresentar o melhor F1-score entre os modelos candidatos avaliados nessa etapa.

### Hiperparâmetros selecionados

| Hiperparâmetro | Valor |
|---|---|
| class_weight | balanced |
| max_depth | 10 |
| min_samples_leaf | 10 |

### Resultados

| Métrica | Validação cruzada | Teste |
|---|---:|---:|
| Acurácia | 70,64% | 73,49% |
| Precisão | 57,99% | 62,88% |
| Recall | 74,84% | 74,42% |
| F1-score | 65,33% | 68,16% |

O modelo foi exportado juntamente com seu pipeline de pré-processamento utilizando Joblib.

## Estrutura do projeto

```
BookingPredict/
├── backend/
│   ├── model/
│   │   └── booking_model.joblib
│   ├── tests/
│   │   ├── test_data.csv
│   │   └── test_model.py
│   ├── app.py
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── notebook/
│   └── BookingPredict.ipynb
├── .gitignore
├── video/
│   └── apresentação.mp4
└── README.md
```

## Como executar

### Pré-requisitos

- Python 3.13
- Git

### Configuração do ambiente

Na raiz do projeto, crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

No Linux ou macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r backend/requirements.txt
```

### Executando o backend

Em um terminal, execute:

```bash
python backend/app.py
```

A API estará disponível em http://localhost:5000.

### Executando o frontend

Em outro terminal, execute:

```bash
python -m http.server 8080 --bind 127.0.0.1 --directory frontend
```

Acesse a aplicação pelo navegador:

http://localhost:8080

## Endpoints da API

| Método | Endpoint | Descrição |
|---|---|---|
| GET | /health | Verifica a disponibilidade da API |
| POST | /predict | Realiza a previsão de cancelamento |

## Testes automatizados

Os testes automatizados verificam se o modelo atende aos critérios mínimos de desempenho estabelecidos para o projeto.

| Métrica | Limite mínimo |
|---|---:|
| Acurácia | 71% |
| Precisão | 60% |
| Recall | 72% |
| F1-score | 66% |

Para executar os testes, utilize:

```bash
python -m pytest backend/tests -v
```

O modelo atual foi aprovado nos quatro testes automatizados.

## Segurança e privacidade

Foram adotadas práticas de desenvolvimento seguro, incluindo:

- Validação dos dados de entrada no frontend e backend.
- Restrição das origens permitidas pelo CORS.
- Limitação do tamanho das requisições.
- Não utilização de identificadores pessoais diretos como atributos preditores.
- Carregamento do modelo a partir de um arquivo local confiável.

## Limitações

O modelo foi desenvolvido utilizando dados históricos de dois hotéis, não sendo possível garantir o mesmo desempenho em outros estabelecimentos ou períodos.

A disponibilidade de todos os atributos no momento inicial da reserva não foi comprovada.

As previsões devem ser utilizadas como apoio à tomada de decisão, não representando uma garantia de cancelamento ou confirmação da reserva.

## Autor

Gabriel Gomes

Projeto acadêmico — Pós-graduação em Engenharia de Software — PUC-Rio.
