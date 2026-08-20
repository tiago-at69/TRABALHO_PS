# VAGO — Sistema de Gestão de Reservas

Projeto da disciplina de Desenvolvimento Web, implementado em **Flask + PostgreSQL**, seguindo a arquitetura:

`Controller -> Service (caso de uso) -> Repository -> Procedure/Function do banco`

## Funcionalidades implementadas

Além do CRUD básico, foram implementadas consultas e regras de negócio que usam filtros, ordenações, `WHERE`, `JOIN`, agregações e validações no banco:

1. **Busca de restaurantes**
   - filtro por nome/endereço;
   - filtro por categoria;
   - filtro por capacidade;
   - ordenação por nome, avaliação ou capacidade;
   - cálculo da média e quantidade de avaliações;
   - combinação de restaurantes, mesas e avaliações.
2. **Ranking de restaurantes** por avaliação.
3. **Disponibilidade de mesas** por restaurante, data/hora e quantidade de pessoas.
4. **Criação de reserva com validação de disponibilidade**.
5. **Confirmação de reserva**.
6. **Cancelamento automático de reservas pendentes próximas do horário**, reduzindo no-show.
7. **Fila de espera**: entrada, posição e chamada do próximo cliente.
8. **Busca de cardápio** por restaurante e termo.
9. **Consulta de promoções ativas** por período.
10. **Resumo de avaliações** por restaurante.
11. **Relatórios de ocupação** por dia e resumo gerencial.
12. **Frontend** com telas para busca, reservas, fila, cardápio, promoções e relatórios.

## Estrutura

```text
vago-sistema-ps/
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── init_db.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── controllers/
│   ├── models/
│   ├── repositories/
│   ├── services/
│   ├── templates/          # HTML servido pelo Flask (render_template)
│   │   └── index.html
│   ├── static/              # CSS, JS e outros arquivos estaticos
│   │   ├── css/style.css
│   │   └── js/app.js
│   └── database/create_database.sql
└── docker-compose.yml
```

O frontend não é mais um arquivo solto: ele é servido pelo próprio Flask.
- `templates/` guarda o HTML (renderizado com `render_template`);
- `static/` guarda CSS e JS (servidos automaticamente pelo Flask em `/static/...`).

## Models

- `Cliente`
- `Restaurante`
- `Mesa`
- `Reserva`
- `Cardapio`
- `Promocao`
- `FilaEspera`
- `Avaliacao`

Os Models representam as entidades e ficam responsáveis pela representação e pelo CRUD básico quando necessário.

## Repositories e procedures/functions

As consultas além do CRUD são encapsuladas nos Repositories e executadas por functions PostgreSQL:

| Repository | Function | Objetivo |
|---|---|---|
| `RestauranteRepository` | `fn_buscar_restaurantes` | filtros + JOIN + agregação + ordenação |
| `RestauranteRepository` | `fn_ranking_restaurantes` | ranking |
| `ReservaRepository` | `fn_mesas_disponiveis` | disponibilidade de mesas |
| `ReservaRepository` | `fn_criar_reserva` | validação + criação de reserva |
| `ReservaRepository` | `fn_confirmar_reserva` | confirmação |
| `ReservaRepository` | `fn_cancelar_nao_confirmadas` | cancelamento automático |
| `FilaRepository` | `fn_entrar_fila` | entrada e posição |
| `FilaRepository` | `fn_posicao_fila` | posição da fila |
| `FilaRepository` | `fn_chamar_proximo` | chamada por ordem de chegada |
| `CardapioRepository` | `fn_buscar_cardapio` | busca filtrada |
| `PromocaoRepository` | `fn_promocoes_ativas` | promoções no período atual |
| `AvaliacaoRepository` | `fn_resumo_avaliacoes` | agregação das notas |
| `RelatorioRepository` | `fn_relatorio_ocupacao` | ocupação por dia |
| `RelatorioRepository` | `fn_relatorio_resumo` | indicadores gerenciais |

O arquivo `backend/database/create_database.sql` cria tabelas, índices e todas as functions.

## Services

Cada conjunto de regras foi separado em casos de uso:

- `RestauranteBuscaService`
- `RestauranteRankingService`
- `DisponibilidadeService`
- `CriarReservaService`
- `ConfirmarReservaService`
- `CancelarNaoConfirmadasService`
- `EntrarFilaService`
- `PosicaoFilaService`
- `ChamarProximoFilaService`
- `BuscarCardapioService`
- `PromocoesAtivasService`
- `ResumoAvaliacoesService`
- `RelatorioOcupacaoService`
- `RelatorioResumoService`

## Rotas da API

### Status
- `GET /api/status`

### Clientes — CRUD básico
- `GET /api/clientes`
- `POST /api/clientes`
- `PUT /api/clientes/<id>`
- `DELETE /api/clientes/<id>`

### Restaurantes
- `GET /api/restaurantes`
- `POST /api/restaurantes`
- `PUT /api/restaurantes/<id>`
- `DELETE /api/restaurantes/<id>`
- `GET /api/restaurantes/buscar?termo=&categoria=&capacidade=&ordem=avaliacao`
- `GET /api/restaurantes/ranking?limite=10`

### Reservas
- `GET /api/reservas/disponibilidade?restaurante_id=1&data_reserva=2026-08-10T19:00:00&pessoas=2`
- `POST /api/reservas`
- `PATCH /api/reservas/<id>/confirmar`
- `POST /api/reservas/cancelar-nao-confirmadas`

### Fila
- `POST /api/fila`
- `GET /api/fila/<restaurante_id>/posicao?fila_id=1`
- `POST /api/fila/<restaurante_id>/chamar-proximo`

### Cardápio e promoções
- `GET /api/cardapios/<restaurante_id>?termo=hamburguer`
- `GET /api/promocoes/ativas?restaurante_id=1`

### Avaliações
- `GET /api/avaliacoes/restaurante/<restaurante_id>/resumo`

### Relatórios
- `GET /api/relatorios/ocupacao?restaurante_id=1&inicio=2026-08-01&fim=2026-08-31`
- `GET /api/relatorios/resumo?restaurante_id=1&inicio=2026-08-01&fim=2026-08-31`

## Execução

### 1. Subir PostgreSQL

Com Docker:

```bash
docker compose up -d
```

Ou use uma instalação local do PostgreSQL e crie o banco `vago_sistema_ps`.

### 2. Backend

```bash
cd backend
python -m venv venv
```

Linux/macOS:

```bash
source venv/bin/activate
```

Windows:

```powershell
venv\Scripts\activate
```

Instale:

```bash
pip install -r requirements.txt
```

Crie o `.env` a partir do `.env.example` e ajuste `DATABASE_URL` se necessário.

Inicialize banco, tabelas, índices e functions:

```bash
python init_db.py
```

Execute:

```bash
python app.py
```

A API ficará em `http://localhost:5000/api/status`.

### 3. Frontend

Com a API rodando, é só abrir o navegador em `http://localhost:5000/` — o Flask já serve a página (`templates/index.html`, `static/css/style.css` e `static/js/app.js`).

## Observação sobre GitHub/Classroom

O código está preparado para ser versionado e enviado ao repositório da equipe. O envio para o GitHub depende das credenciais/permissões do proprietário do repositório, portanto não é realizado automaticamente por este pacote.
