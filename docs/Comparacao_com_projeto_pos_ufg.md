# Comparação com `projeto_pos_ufg-main`

## Resultado

O `micro-api-tarefas-main` foi evoluído para cobrir as funcionalidades técnicas existentes no `projeto_pos_ufg-main`.

| Recurso | Antes | Agora |
|---|---|---|
| CRUD de tarefas | Parcial, memória | Completo, SQLite persistente |
| Modelo | Pydantic único | SQLAlchemy + Pydantic schemas |
| Persistência | Lista em memória | SQLAlchemy/SQLite |
| Repository | Funções sobre lista | `TaskRepository` com Session |
| Service | CRUD simples | Regras de negócio + repository |
| Prioridade automática | Não | `PriorityAdvisor` |
| Filtro por conclusão | Não | `GET /tasks/?completed=` |
| Alteração de status | Não | `PATCH /tasks/{id}/complete` |
| Validação de título | Básica | 1–120 caracteres no schema |
| CORS | Não | Sim |
| Swagger/OpenAPI | Sim | Sim |
| Testes unitários | Não | Service + PriorityAdvisor |
| Testes de integração | Não | Endpoints com TestClient |
| Frontend React | Não | React + TypeScript + Axios + RHF + Zod |
| Protótipos/requisitos | Não | Documentação e wireframes |
| Configuração `.env` | Não | `.env.example` + `DATABASE_URL` |
| Scripts Windows | Não | scripts PowerShell |

## Diferença intencional

O `TaskRepository` foi implementado de verdade. No projeto de referência, o arquivo de repository existia, mas o acesso ao banco ainda estava concentrado no service. A nova versão, portanto, mantém a equivalência funcional e melhora a separação de responsabilidades.

## Validação realizada

A suíte copiada/adaptada do projeto de referência foi executada no `micro-api-tarefas-main`:

- **12 testes aprovados**
- CRUD validado
- filtro por status validado
- PATCH de conclusão validado
- HTTP 404 validado
- sugestão automática de prioridade validada
- camada de service validada
