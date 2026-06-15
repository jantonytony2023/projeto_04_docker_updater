# Projeto 04 - Atualizador Automático de Containers Docker

## Descrição

Este projeto tem como objetivo monitorar imagens Docker utilizando a tag `latest`, verificando periodicamente se existe uma nova versão disponível no Docker Hub.

Quando uma atualização é detectada, o sistema realiza automaticamente:

1. Consulta ao Docker Hub para obter o digest remoto da imagem.
2. Comparação entre o digest remoto e o digest local.
3. Download da nova versão da imagem.
4. Parada do container em execução.
5. Remoção do container antigo.
6. Criação de um novo container utilizando a imagem atualizada.
7. Registro de todas as operações em arquivo de log.

---

## Objetivos

- Automatizar o processo de atualização de containers Docker.
- Utilizar a API do Docker Hub para verificação de versões.
- Utilizar a SDK Docker para Python.
- Garantir que o serviço seja restaurado após a atualização.
- Registrar eventos para auditoria e monitoramento.

---

## Tecnologias Utilizadas

- Python 3.12
- Docker Engine
- Docker Hub API
- Docker SDK for Python
- Schedule
- Logging

---

## Estrutura do Projeto

```text
projeto_04/
├── config/
│   ├── __init__.py
│   └── config.py
│
├── docker_api/
│   ├── __init__.py
│   ├── docker_client.py
│   └── dockerhub.py
│
├── updater/
│   ├── __init__.py
│   ├── updater.py
│   └── recreate.py
│
├── scheduler/
│   ├── __init__.py
│   └── scheduler.py
│
├── logs/
│   └── updater.log
│
├── main.py
├── docker-compose.yml
└── README.md
```

---

## Funcionamento

### 1. Obtenção do Digest Local

O sistema consulta a imagem armazenada localmente:

```python
client.images.get(image_name)
```

Obtendo o valor SHA256 presente em:

```text
RepoDigests
```

---

### 2. Obtenção do Digest Remoto

O sistema consulta a API do Docker Hub:

```text
https://registry-1.docker.io
```

Obtendo o digest mais recente da tag `latest`.

---

### 3. Comparação

```text
Digest Local
↓
Digest Remoto
↓
Comparação SHA256
```

Se forem iguais:

```text
Nenhuma atualização encontrada
```

Se forem diferentes:

```text
Nova versão disponível
```

---

### 4. Atualização

Quando uma atualização é detectada:

```text
docker pull
↓
stop container
↓
remove container
↓
create container
↓
service restored
```

---

## Configuração

Arquivo:

```text
config/config.py
```

Exemplo:

```python
IMAGE = "nginx:latest"

CONTAINER_NAME = "projeto-nginx"

CHECK_INTERVAL = 60
```

### Parâmetros

| Variável | Descrição |
|-----------|------------|
| IMAGE | Imagem monitorada |
| CONTAINER_NAME | Nome do container |
| CHECK_INTERVAL | Intervalo entre verificações |

---

## Instalação

### Clonar projeto

```bash
git clone <repositorio>
cd projeto_04
```

### Criar ambiente virtual

```bash
python3 -m venv venv
```

### Ativar ambiente

Linux:

```bash
source venv/bin/activate
```

### Instalar dependências

```bash
pip install docker
pip install requests
pip install schedule
```

---

## Execução

Executar:

```bash
python main.py
```

Saída esperada:

```text
Monitor iniciado

Local : sha256:xxxxxxxx
Remoto: sha256:xxxxxxxx

Imagem atualizada
```

ou

```text
Nova versão disponível
Nova imagem baixada
Container recriado com sucesso
```

---

## Logs

Os eventos são registrados em:

```text
logs/updater.log
```

Exemplo:

```text
2026-06-15 15:30:01 - INFO - Verificação iniciada
2026-06-15 15:30:01 - INFO - Digest local: sha256:...
2026-06-15 15:30:02 - INFO - Digest remoto: sha256:...
2026-06-15 15:30:02 - INFO - Imagem atualizada
```

---

## Funcionalidades Implementadas

- Consulta ao Docker Hub API
- Comparação por digest SHA256
- Download automático de imagens
- Recriação automática de containers
- Scheduler periódico
- Registro em arquivo de log
- Configuração centralizada
- Arquitetura modular

---

## Fluxo da Solução

```text
Docker Hub
     │
     ▼
Consulta Digest Remoto
     │
     ▼
Comparação Digest
     │
     ├── Igual
     │      │
     │      ▼
     │  Nenhuma ação
     │
     └── Diferente
            │
            ▼
      Download da Imagem
            │
            ▼
      Remoção do Container
            │
            ▼
      Criação do Novo Container
            │
            ▼
       Serviço Restaurado
```

---

## Autor

José Jantony  


