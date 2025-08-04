"""
Cliente remoto para enviar mensagens para o sistema de filas.
Este script pode ser executado em outro computador na mesma rede.
"""
import requests
import sys
import time

def send_message(server_ip, message, port=5000):
    """Envia uma mensagem para o servidor remoto."""
    try:
        url = f"http://{server_ip}:{port}/send"
        response = requests.post(url, json={'message': message}, timeout=5)
        
        if response.status_code == 200:
            print(f"✓ Mensagem enviada com sucesso: {response.json()}")
            return True
        else:
            print(f"✗ Erro ao enviar mensagem: {response.status_code}")
            print(f"Resposta: {response.text}")
            return False
    except Exception as e:
        print(f"✗ Falha na conexão com o servidor: {e}")
        return False

def check_server_health(server_ip, port=5000):
    """Verifica se o servidor está online."""
    try:
        url = f"http://{server_ip}:{port}/health"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            print(f"✓ Servidor online: {response.json()}")
            return True
        else:
            print(f"✗ Servidor respondendo com erro: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Servidor offline ou inacessível: {e}")
        return False

def get_server_info(server_ip, port=5000):
    """Obtém informações sobre o servidor."""
    try:
        url = f"http://{server_ip}:{port}/info"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            info = response.json()
            print("\n=== Informações do Servidor ===")
            print(f"Serviço: {info.get('service', 'N/A')}")
            print(f"Versão: {info.get('version', 'N/A')}")
            print("\nEndpoints disponíveis:")
            for endpoint, desc in info.get('endpoints', {}).items():
                print(f"  {endpoint}: {desc}")
            return True
        else:
            print(f"✗ Não foi possível obter informações do servidor: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Erro ao acessar informações do servidor: {e}")
        return False

if __name__ == "__main__":
    print("=== Cliente Remoto para Sistema de Filas ===\n")
    
    # Se o IP do servidor foi fornecido como argumento
    if len(sys.argv) > 1:
        server_ip = sys.argv[1]
    else:
        # Caso contrário, pergunte ao usuário
        server_ip = input("Digite o endereço IP do servidor: ")
    
    # Se a porta foi fornecida como segundo argumento
    if len(sys.argv) > 2:
        try:
            port = int(sys.argv[2])
        except ValueError:
            print("Porta inválida. Usando a porta padrão 5000.")
            port = 5000
    else:
        port = 5000
    
    print(f"\nTentando conectar ao servidor em {server_ip}:{port}...")
    
    # Verifica se o servidor está online
    if check_server_health(server_ip, port):
        # Obtém informações sobre o servidor
        get_server_info(server_ip, port)
        
        while True:
            print("\n=== Enviar Mensagem ===")
            print("(Digite 'sair' para encerrar)")
            
            message = input("\nMensagem: ")
            
            if message.lower() == 'sair':
                print("Encerrando cliente.")
                break
            
            if message:
                send_message(server_ip, message, port)
            else:
                print("Mensagem vazia. Tente novamente.")
    else:
        print("\nNão foi possível conectar ao servidor.")
        print("Verifique se:")
        print("1. O servidor está em execução (python api_gateway.py)")
        print("2. O endereço IP está correto")
        print("3. A porta está correta e não está bloqueada pelo firewall")
        print("4. Os computadores estão na mesma rede")
