import socket
import struct
import datetime
import sd_protocol_pb2 as schema
import json


# --- DADOS DO ALUNO E SERVIDOR ---
IP_SERVIDOR = '3.88.99.255'
PORTA = 8082
MATRICULA = '542656'
# ---------------------------------

def enviar_proto(sock, mensagem_proto):
   
    dados_binarios = mensagem_proto.SerializeToString()
    tamanho = len(dados_binarios)
    header = struct.pack('>I', tamanho)
    if len(header + dados_binarios) > 65536:
        print("ERRO Mensagem maior que 64 KB")
        return
    sock.sendall(header + dados_binarios)
    print(f"\n[ENVIOU PROTO]: Tipo {mensagem_proto.WhichOneof('tipo')} ({tamanho} bytes)")

def receber_proto(sock):


    header = sock.recv(4)
    if not header: return None
    (tamanho_msg,) = struct.unpack('>I', header)
    
 
    dados = b""
    while len(dados) < tamanho_msg:
        parte = sock.recv(tamanho_msg - len(dados))
        if not parte: break
        dados += parte
        
    resposta = schema.Resposta()
    resposta.ParseFromString(dados)
    
    if resposta.HasField('ok'):
        print(f"[RECEBEU OK]: {resposta.ok.comando}")
    elif resposta.HasField('erro'):
        print(f"[RECEBEU ERRO]: {resposta.erro.mensagem}")
    

    #Criação de dicionário para visualização

    dict_resposta = {}
        
    if resposta.HasField('ok'):
        dict_resposta["sucesso"] = True
        dict_resposta["comando"] = resposta.ok.comando
        dict_resposta["timestamp"] = resposta.ok.timestamp
        

        if resposta.ok.dados:
            dict_resposta["resultado"] = dict(resposta.ok.dados)
            
    elif resposta.HasField('erro'):
        dict_resposta["sucesso"] = False
        dict_resposta["mensagem"] = resposta.erro.mensagem
        dict_resposta["comando"] = resposta.erro.comando
        if resposta.erro.detalhes:
            dict_resposta["detalhes"] = dict(resposta.erro.detalhes)

    # Imprime formatado
    print(f"[RESPOSTA]:\n{json.dumps(dict_resposta, indent=4, ensure_ascii=False)}")
        
    return resposta


def menu():
    print("\n--- MENU DE OPERAÇÕES (PROTOBUF) ---")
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

    req = schema.Requisicao()
    req.operacao.token = token
    req.operacao.operacao = "echo"
    req.operacao.parametros["mensagem"] = mensagem
    enviar_proto(client, req)
    receber_proto(client)

def soma(client, token):
    numeros_str = input("Digite os números para soma, separados por vírgula: ")
    if(len(numeros_str) > 1000):
        print("ERRO Mais de 1000 números")
        return
    req = schema.Requisicao()
    req.operacao.token = token
    req.operacao.operacao = "soma"
    req.operacao.parametros["numeros"] = numeros_str
    enviar_proto(client, req)
    receber_proto(client)

def timestamp(client, token):
    req = schema.Requisicao()
    req.operacao.token = token
    req.operacao.operacao = "timestamp"
    enviar_proto(client, req)
    receber_proto(client)

def status(client, token):
    det = input("Deseja detalhes? (s/n): ").lower()
    if det == 's':
        detalhe = "true"
    elif det == 'n':
        detalhe = "false"
    else:
        print("ERRO Opção inválida")
        return


    req = schema.Requisicao()
    req.operacao.token = token
    req.operacao.operacao = "status"
    req.operacao.parametros["detalhado"] = detalhe
    enviar_proto(client, req)
    receber_proto(client)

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

    req = schema.Requisicao()
    req.operacao.token = token
    req.operacao.operacao = "historico"
    req.operacao.parametros["limite"] = limite
    enviar_proto(client, req)
    receber_proto(client)

def logout(client, token):
    req = schema.Requisicao()
    req.logout.token = token
    enviar_proto(client, req)
    receber_proto(client)
    client.close()

def main():
    try:
        print(f"Conectando via PROTOBUF em {IP_SERVIDOR}:{PORTA}...")
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((IP_SERVIDOR, PORTA))

        #Autenticação
        req_auth = schema.Requisicao()
        req_auth.auth.aluno_id = MATRICULA
        req_auth.auth.timestamp_cliente = datetime.datetime.now().isoformat()
        
        enviar_proto(client, req_auth)
        resp = receber_proto(client)

        if not resp.HasField('ok'):
            print("Erro login")
            return

        token = resp.ok.dados.get('token')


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
                    case _:
                        print("Opção inválida.")
            except Exception as e:
                print(f"Erro na operação: {e}")

    except Exception as e:
        print(f"Erro fatal: {e}")
    finally:
        try:
            client.close()
        except:
            pass

if __name__ == "__main__":
    main()