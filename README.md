# ETL com IA Generativa — Santander Dev Week 2023

Pipeline **ETL** em Python que usa **IA Generativa (Google Gemini)** para criar mensagens de marketing personalizadas sobre investimentos para os clientes de uma API bancária fictícia.

Projeto desenvolvido durante o bootcamp de Python e Ciência de Dados da [DIO](https://www.dio.me), com base no desafio da **Santander Dev Week 2023**.

## Como funciona

```
SDW2023.csv ──► Extract ──► Transform ──► Load ──► API
 (IDs dos         GET        Gemini gera    PUT      (campo "news"
  clientes)    /users/{id}   a mensagem   /users/{id}  de cada cliente)
```

| Etapa | O que acontece |
|---|---|
| **Extract** | Lê os IDs do arquivo `SDW2023.csv` com `pandas` e busca cada cliente na API com `GET /users/{id}` usando `requests`. IDs que não existem (404) são ignorados com um aviso. |
| **Transform** | Para cada cliente, o Gemini gera uma mensagem de até 100 caracteres sobre a importância de investir. A função `mensagem_valida` confere se o texto não está vazio e respeita o limite. Se a mensagem for inválida, uma mensagem de reserva é usada. A mensagem entra na lista `news` do cliente. |
| **Load** | Envia o cliente atualizado de volta para a API com `PUT /users/{id}`. Depois, o notebook busca os clientes de novo para confirmar que a mensagem foi gravada. |

## A API

A API é um projeto de código aberto da DIO feito com Java 17 e Spring Boot 3. Ela guarda clientes fictícios (conta, cartão, funcionalidades e notícias).

- Repositório: https://github.com/digitalinnovationone/santander-dev-week-2023-api
- Documentação (Swagger), quando a API roda localmente: http://localhost:8080/swagger-ui.html

A versão hospedada pela DIO (`sdw-2023-prd.up.railway.app`) foi descontinuada, por isso a API é executada localmente.

## Como executar

### Pré-requisitos
- Java 17
- Python 3.11 ou superior
- Uma chave de API do Gemini, gratuita em https://aistudio.google.com/apikey

### 1. Subir a API
```powershell
git clone https://github.com/digitalinnovationone/santander-dev-week-2023-api
cd santander-dev-week-2023-api
.\gradlew bootRun --args="--spring.profiles.active=dev"
```
Deixe esse terminal aberto. A API usa um banco H2 em memória, então os dados **somem** quando ela é encerrada.

> Se o Gradle reclamar da versão do Java, confirme que o `JAVA_HOME` aponta para o JDK 17.

### 2. Criar os clientes de teste
Em outro terminal, nesta pasta:
```powershell
pip install requests pandas google-genai
python criar_clientes.py
```
Devem aparecer cinco respostas `201`. O primeiro cliente (ID 1) é protegido pela API e não pode ser alterado, por isso ele é descartável e os demais ficam com os IDs 2 a 5.

### 3. Rodar o ETL
Abra `etl.ipynb` (VS Code ou Jupyter) e execute as células em ordem. A chave do Gemini é pedida pela célula com `getpass` e **não fica salva no código**.

## Estrutura do repositório

| Arquivo | Função |
|---|---|
| `etl.ipynb` | Notebook com o pipeline ETL |
| `criar_clientes.py` | Cria os clientes de teste na API |
| `SDW2023.csv` | IDs dos clientes que serão processados |

## Tecnologias
Python · pandas · requests · Google Gemini API · Spring Boot (API)

## Observações
- Os clientes e seus dados são **fictícios**.
- A chave da API do Gemini nunca deve ser escrita no código nem enviada ao GitHub.
