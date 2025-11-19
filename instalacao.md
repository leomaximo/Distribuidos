# Guia de Instalação e Execução

## Trabalho de Sistemas Distribuídos: Comunicação via Sockets
Este projeto inclui três clientes Python que se comunicam com um servidor remoto utilizando diferentes formatos de serialização: **Strings (texto puro)**, **JSON** e **Protocol Buffers (Protobuf)**.

---
## 1. Requisitos do Sistema
- **Python 3.12** ou superior
- Acesso à internet (conexão com o servidor `3.88.99.255`)
- Gerenciador de pacotes **pip**

---
## 2. Configuração do Ambiente
Recomenda-se utilizar um ambiente virtual para evitar conflitos de dependências.

### 2.1 Criar e Ativar Ambiente Virtual (VENV)
No terminal, dentro da pasta do projeto, execute:

#### **Linux / macOS**
```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate
```

#### **Windows**
```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
venv\Scripts\activate
```

---
### 2.2 Instalar Dependências
O cliente que utiliza Protobuf requer uma biblioteca adicional. Com o ambiente virtual ativado, execute:
```bash
pip install "protobuf>=5.26.0"
```

---
## 3. Execução dos Clientes
Com a VENV ativada, execute qualquer um dos clientes conforme desejado. Cada cliente utiliza uma porta distinta do servidor.

### **Cliente 1 — Strings (Texto Puro)**
- **Porta:** 8080
- As mensagens são estruturadas com delimitadores `|`
- **Comando:**
```bash
python cliente_strings.py
```

### **Cliente 2 — JSON**
- **Porta:** 8081
- Usa objetos JSON para serialização
- **Comando:**
```bash
python cliente_json.py
```

### **Cliente 3 — Protocol Buffers**
- **Porta:** 8082
- Usa serialização binária baseada no arquivo `sd_protocol.proto`
- **Comando:**
```bash
python cliente_protobuf.py
```

---
## 4. Estrutura do Projeto
- **cliente_strings.py** — Cliente socket usando Strings
- **cliente_json.py** — Cliente socket usando JSON
- **cliente_protobuf.py** — Cliente socket usando Protobuf
- **sd_protocol.proto** — Definição do esquema (IDL) do Protobuf
- **sd_protocol_pb2.py** — Código gerado pelo `protoc` (não editar manualmente)

---
## 5. Atualizar Arquivos Protobuf (Opcional)
Se o arquivo `sd_protocol.proto` for modificado, é necessário regenerar o código Python.

Requer ter o compilador **protoc** instalado. Então execute:
```bash
protoc --python_out=. sd_protocol.proto
```

