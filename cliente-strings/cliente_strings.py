import socket
import datetime
import json

# --- DADOS DO ALUNO E SERVIDOR ---
IP_SERVIDOR = '3.88.99.255'
PORTA = 8080
MATRICULA = '542656'
# ---------------------------------

def enviar_msg(sock, msg):
    msg_final = msg + "\n"
    if len(msg_final.encode('utf-8')) > 65536:
        print("ERRO Mensagem maior que 64 KB")
        return
    sock.sendall(msg_final.encode('utf-8'))
    print(f"\n[ENVIOU]: {msg}")

def receber_msg(sock):
    dados = b""
    while True:
        parte = sock.recv(4096)
        if not parte: break
        dados += parte
        if b'\n' in dados: break
    
    resposta = dados.decode('utf-8').strip()


    # --- FORMATAÇÃO VISUAL ---
    # Transforma: "OK|chave=valor|FIM" em um dicionário para ficar bonito
    partes = resposta.split('|')
    dicionario_visual = {}
    # O primeiro item costuma ser o status (OK, ERROR, AUTH, etc)
    if partes:
        dicionario_visual["status"] = partes[0]
    
    # Processa os campos chave=valor
    for item in partes[1:]:
        if '=' in item:
            chave, valor = item.split('=', 1)
            dicionario_visual[chave] = valor
        elif item == "FIM":
            pass # Ignora o marcador de fim
        else:
            # Caso tenha algum campo sem valor
            dicionario_visual[f"info_{item}"] = item

    # Imprime formatado igual ao JSON
    print(f"[RESPOSTA]:\n{json.dumps(dicionario_visual, indent=4, ensure_ascii=False)}")
    
    return resposta





def extrair_token(resposta_str):
  
    try:
        partes = resposta_str.split('|')
        for parte in partes:
            if parte.startswith('token='):
                return parte.split('=')[1]
    except:
        return None
    return None

def menu():
    print("\n--- MENU DE OPERAÇÕES (STRINGS) ---")
    print("1. ECHO")
    print("2. SOMA")
    print("3. TIMESTAMP")
    print("4. STATUS")
    print("5. HISTÓRICO")
    print("6. LOGOUT")
    escolha = input("Escolha uma operação (1-6): ")
    return escolha

def echo(client, token):
    mensagem = input("Digite a mensagem para o echo: ")
    if not mensagem:
        print("ERRO Mensagem vazia")
        return

    msg_op = f"OP|token={token}|operacao=echo|mensagem={mensagem}|FIM"
    enviar_msg(client, msg_op)
    receber_msg(client)

def soma(client, token):
    numeros_str = input("Digite os números para soma, separados por vírgula: ")
    if(len(numeros_str) > 1000):
        print("ERRO Mais de 1000 números")
        return
    if not numeros_str:
        print("ERRO Nenhum numero enviado")
        return
    msg_op = f"OP|token={token}|operacao=soma|nums={numeros_str}|FIM"
    enviar_msg(client, msg_op)
    receber_msg(client)

def tempo(client, token):
    msg_time = f"OP|token={token}|operacao=timestamp|FIM"
    enviar_msg(client, msg_time)
    receber_msg(client)

def status(client, token):
    det = input("Deseja detalhes? (s/n): ").lower()
    if det == 's':
        detalhe = "true"
    elif det == 'n':
        detalhe = "false"
    else:
        print("ERRO Opção inválida")
        return

    msg_op = f"OP|token={token}|operacao=status|detalhado={detalhe}|FIM"
    enviar_msg(client, msg_op)
    receber_msg(client)

def historico(client, token):
    limite = input("Quantas operações no histórico? (padrão 10 e maximo 100): ")
    if not limite:
        limite = "10"
    elif int(limite) > 100:
        print("ERRO Limite máximo é 100")
        return
    elif int(limite) < 1:
        print("ERRO Limite mínimo é 1")
        return
    msg_op = f"OP|token={token}|operacao=historico|limite={limite}|FIM"
    enviar_msg(client, msg_op)
    receber_msg(client)

def logout(client, token):
    msg_op = f"LOGOUT|token={token}|FIM"
    enviar_msg(client, msg_op)
    receber_msg(client)
    client.close()

def main():
    try:
        print(f"Conectando via STRINGS em {IP_SERVIDOR}:{PORTA}...")
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((IP_SERVIDOR, PORTA))

        # 1. Autenticação
        timestamp = datetime.datetime.now().isoformat()
        msg_auth = f"AUTH|aluno_id={MATRICULA}|timestamp={timestamp}|FIM"
        enviar_msg(client, msg_auth)
        resp_auth = receber_msg(client)

        if "ERROR" in resp_auth:
            print("Erro no login.")
            return

        token = extrair_token(resp_auth)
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
                        tempo(client, token)
                    case "4":
                        status(client, token)
                    case "5":
                        historico(client, token)
                    case "6":
                        logout(client, token)
                        break
                    case _:
                        print("Opção inválida.")
            except Exception as e:
                print(f"Erro na operação escolhida: {e}")

    except Exception as e:
        print(f"Erro fatal: {e}")
    finally:
        try:
            client.close()
        except:
            pass

if __name__ == "__main__":
    main()