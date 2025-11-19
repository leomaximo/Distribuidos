# TriProtocol Client — Sistemas Distribuídos (UFC)

Implementação de três clientes TCP para comunicação com servidores remotos utilizando diferentes formatos de serialização:

- **Strings (Texto Puro)** — Porta 8080  
- **JSON** — Porta 8081  
- **Protocol Buffers (Protobuf)** — Porta 8082  

Este projeto integra o trabalho prático da disciplina **Sistemas Distribuídos**, cujo objetivo é comparar protocolos de comunicação, medir desempenho e analisar trade-offs entre simplicidade, legibilidade e eficiência.

---

## 🧩 Arquitetura Geral

Cada cliente estabelece uma conexão TCP com um servidor remoto (AWS EC2) fornecido pelo professor.  
O fluxo de comunicação é composto por:

1. **Autenticação com matrícula (AUTH)**
2. Recebimento e armazenamento do **token de sessão**
3. Execução das operações:
   - `echo`
   - `soma`
   - `timestamp`
   - `status`
   - `historico`
4. **Logout** e encerramento da sessão

Todas as comunicações seguem o padrão do protocolo correspondente (Strings, JSON ou Protobuf).

---

## 📦 Estrutura do Projeto

.
├── README.md
├── requirements.txt
├── cliente_strings.py
├── cliente_json.py
├── cliente_protobuf.py
├── sd_protocol.proto
└── sd_protocol_pb2.py # Gerado automaticamente


