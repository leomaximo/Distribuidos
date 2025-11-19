import socket
import json
import datetime

# --- DADOS DO ALUNO E SERVIDOR ---
IP_SERVIDOR = '3.88.99.255'
PORTA = 8081
MATRICULA = '542656'
# ---------------------------------

def enviar_json(sock, dados):
    msg = json.dumps(dados) + "\n"
    if len(msg.encode('utf-8')) > 65536:
        print("ERRO Mensagem maior que 64 KB")
        return
    sock.sendall(msg.encode('utf-8'))
    print(f"\n[ENVIOU JSON]: {json.dumps(dados)}")
    


def receber_json(sock):

    dados = sock.recv(4096)
    
    try:
        resp = json.loads(dados.decode('utf-8').strip())
        print(f"[RECEBEU JSON]: {json.dumps(resp, indent=2, ensure_ascii=False)}")
        #json_formatado = json.dumps(resp, indent=4, ensure_ascii=False)
        
        #Sprint(f"[RESPOSTA]:\n{json_formatado}")
        return resp
    except:
        print(f"Erro ao decodificar: {dados}")
        return {}
  
def menu():
    print("\n--- MENU DE OPERAÇÕES ---")
    print("1. ECHO")
    print("2. SOMA")
    print("3. TIMESTAMP")
    print("4. STATUS")
    print("5. HISTÓRICO")
    print("6. LOGOUT")
    escolha = input("Escolha uma operação (1-6): ")
    return escolha


def echo(client, token):
    mensagem = input("digite a mensagem para o echo: ")
    if not mensagem:
        print("ERRO Mensagem vazia")
        return
    req_op = {
        "tipo": "operacao",
        "token": token,
        "operacao": "echo",
        "parametros": {"mensagem": mensagem},
        "timestamp": datetime.datetime.now().isoformat()
    }
    enviar_json(client, req_op)
    receber_json(client)


def soma(client, token):

    numeros_str = input("Digite os números para soma, separados por vírgula: ")
    if(len(numeros_str) > 1000):
        print("ERRO Mais de 1000 números")
        return
    if not numeros_str:
        print("ERRO Mensagem vazia")
        return
    numeros = [float(num) for num in numeros_str.split(',')]
    req_soma = {
        "tipo": "operacao",
        "token": token,
        "operacao": "soma",
        "parametros": {
            "numeros": numeros
        },
        "timestamp": datetime.datetime.now().isoformat()
    }
    enviar_json(client, req_soma)
    receber_json(client)


def timestamp(client, token):
    req_time = {
        "tipo": "operacao",
        "token": token,
        "operacao": "timestamp",
        "parametros": {},
        "timestamp": datetime.datetime.now().isoformat()
    }
    enviar_json(client, req_time)
    receber_json(client)

def status(client, token):
    det = input("Deseja detalhes? (s/n): ").lower()
    if det == 's':
        detalhe = "true"
    elif det == 'n':
        detalhe = "false"
    else:
        print("ERRO Opção inválida")
        return

    req_status = {
        "tipo": "operacao",
        "token": token,
        "operacao": "status",
        "parametros": {
            "detalhado": detalhe
        },
        "timestamp": datetime.datetime.now().isoformat()
    }
    enviar_json(client, req_status)
    receber_json(client)

def historico(client, token):
    limite = input("Quantas operações no histórico? (padrão 10 e maximo 100): ")
    if not limite:
        limite = 10
    elif int(limite) > 100:
        print("ERRO Limite máximo é 100")
        return
    elif int(limite) < 1:
        print("ERRO Limite mínimo é 1")
        return
    req_hist = {
        "tipo": "operacao",
        "token": token,
        "operacao": "historico",
        "parametros": {
            "limite": 10
        },
        "timestamp": datetime.datetime.now().isoformat()
    }
    enviar_json(client, req_hist)
    receber_json(client)

def logout(client, token):
    req_out = {
        "tipo": "logout",
        "token": token,
        "timestamp": datetime.datetime.now().isoformat()
    }
    enviar_json(client, req_out)
    receber_json(client)
    client.close()
    


def main():
    try:
        print(f"Conectando via JSON em {IP_SERVIDOR}:{PORTA}...")
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((IP_SERVIDOR, PORTA))

        req_auth = {
            "tipo": "autenticar",
            "aluno_id": MATRICULA,
            "timestamp": datetime.datetime.now().isoformat()
        }
        enviar_json(client, req_auth)
        resp = receber_json(client)

        if not resp.get("sucesso"):
            print("Erro login")
            return

        token = resp.get("token")


        if not token and "resultado" in resp:
             token = resp["resultado"].get("token")
             
        print(f"--> TOKEN OBTIDO: {token}")

        while True:
            escolha = menu()
            try:
                match escolha:
                    case "1":
                        echo(client, token)
                    case "2":
                        soma(client, token)
                    case "3":
                        timestamp(client, token)
                    case "4":
                        status(client, token)
                    case "5":
                        historico(client, token)
                    case "6":
                        logout(client, token)
                        break
            except Exception as e:
                print(f"Erro na operação escolhida: {e}")



    except Exception as e:
        print(f"Erro: {e}")
    finally:
        client.close()
    

if __name__ == "__main__":
    main()