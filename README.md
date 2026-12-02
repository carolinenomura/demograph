# Demograph

Painel de acompanhamento populacional dos municípios brasileiros para apoio à decisão de gestores,
com dados de população do IBGE (estimativa 2025).

Projeto desenvolvido durante o treinamento da **UFRJ Analytica**.

🌐 **Demo online:** https://demograph.streamlit.app/

> O backend roda no plano gratuito do Render e dorme após 15 minutos sem uso: a primeira resposta pode levar cerca de 1 minuto.

**Stack:** FastAPI · SQLite · Streamlit · Plotly · Pandas

## O que faz

**Análise** (agregações feitas no banco, direto em SQL):
- KPIs: total de municípios, total de estados, população total, ano de referência e município mais populoso
- Top N municípios mais populosos (tabela e gráfico de barras, quantidade configurável)
- População por região (donut)
- População por estado, com filtro por região (barras)
- Distribuição da população dos municípios (histograma)
- Municípios × população média por estado (dispersão, colorida por região)
- Região × porte do município (mapa de calor; pequeno ≤ 20 mil, médio ≤ 100 mil, grande acima disso)

**Gestão:**
- CRUD de municípios (o id novo é gerado como `MAX(id_municipio) + 1`)
- CRUD de anotações do gestor por município (status, prioridade, observação e responsável)

## Estrutura

```
backend/
  app/main.py                                 # app FastAPI
  app/endpoints/demograph_endpoints.py  # rotas de análise e CRUD (prefixo /caroline-nomura)
  database.db                                 # banco SQLite do IBGE (precisa estar aqui)
  requirements.txt
frontend/
  app.py                                      # painel em Streamlit, consome a API via requests
  requirements.txt
render.yaml                                   # deploy do backend no Render
```

A tabela `acompanhamento_gestor`, das anotações do gestor, não vem no banco original:
a API a cria sozinha na primeira execução.

## Rodando localmente

```bash
# Backend (copie o database.db para backend/ antes)
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
# documentação interativa em http://127.0.0.1:8000/docs

# Frontend (outro terminal)
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

## Deploy

- **Backend (Render):** Web Service com root `backend`, build `pip install -r requirements.txt` e
  start `uvicorn app.main:app --host 0.0.0.0 --port $PORT` (ou use o `render.yaml` como Blueprint).
- **Frontend (Streamlit Community Cloud):** arquivo principal `frontend/app.py` e, em
  *Advanced settings → Secrets*: `BACKEND_URL = "https://SEU-BACKEND.onrender.com"`

> No plano gratuito do Render o backend dorme após 15 minutos sem uso (a primeira resposta leva
> cerca de 1 minuto) e o disco é efêmero: municípios e anotações cadastrados na demo voltam ao
> estado original do banco quando o serviço reinicia.
