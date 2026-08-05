# Micro-API de Tarefas

MVP de uma API REST para cadastrar e acompanhar tarefas. A aplicação usa FastAPI e mantém os dados em memória; portanto, eles são reiniciados quando o servidor é encerrado.

## Funcionalidades

- Criar tarefa (`POST /tasks/`)
- Listar tarefas (`GET /tasks/`)
- Buscar tarefa por identificador (`GET /tasks/{id}`)
- Atualizar campos de uma tarefa (`PUT /tasks/{id}`)
- Excluir tarefa (`DELETE /tasks/{id}`)

O identificador é gerado pela API. O título é obrigatório e tem entre 1 e 120 caracteres.

## Documentação de requisitos

- [Artefatos de especificação](docs/Artefatos_Especificacao.md)
- [Fluxos dos protótipos](docs/prototipos/fluxos.md)
- [Wireframe da lista](docs/prototipos/wireframe-lista.html)
- [Wireframe do formulário](docs/prototipos/wireframe-formulario.html)
- [Texto sugerido para o fórum](docs/Postagem_Forum.md)

## Tecnologias

- Python
- FastAPI
- Pydantic

## Como executar

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Com o servidor em execução, acesse a documentação interativa em `http://127.0.0.1:8000/docs`.
