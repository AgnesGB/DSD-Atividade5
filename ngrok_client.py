"""
Cliente remoto que funciona com URLs ngrok (sem precisar mexer no firewall).
"""
import requests
import sys
import time

def parse_url(url_input):
    """Converte URL ngrok para host e porta apropriados."""
    if url_input.startswith('http://') or url_input.startswith('https://'):
        # URL completa do ngrok
        if url_input.startswith('https://'):
            return url_input.replace('https://', ''), 443, True
        else:
            return url_input.replace('http://', ''), 80, False
    else:
        # IP normal
        return url_input, 5000, False

def send_message(host, message, port=5000, is_https=False):
    """Envia uma mensagem para o servidor remoto."""
    try:
        protocol = 'https' if is_https else 'http'
        url = f"{protocol}://{host}:{port}/send" if port != 80 and port != 443 else f"{protocol}://{host}/send"
        
        response = requests.post(url, json={'message': message}, timeout=10)
        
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

def check_server_health(host, port=5000, is_https=False):
    """Verifica se o servidor está online."""
    try:
        protocol = 'https' if is_https else 'http'
        url = f"{protocol}://{host}:{port}/health" if port != 80 and port != 443 else f"{protocol}://{host}/health"
        
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            print(f"✓ Servidor online: {response.json()}")
            return True
        else:
            print(f"✗ Servidor respondendo com erro: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Servidor offline ou inacessível: {e}")
        return False

def get_server_info(host, port=5000, is_https=False):
    """Obtém informações sobre o servidor."""
    try:
        protocol = 'https' if is_https else 'http'
        url = f"{protocol}://{host}:{port}/info" if port != 80 and port != 443 else f"{protocol}://{host}/info"
        
        response = requests.get(url, timeout=10)
        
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
    print("=== Cliente Remoto para Sistema de Filas (Ngrok Support) ===\n")
    
    # Se o endereço foi fornecido como argumento
    if len(sys.argv) > 1:
        url_input = sys.argv[1]
    else:
        print("Exemplos de uso:")
        print("  python ngrok_client.py 192.168.1.100")
        print("  python ngrok_client.py abc123.ngrok.io")
        print("  python ngrok_client.py https://abc123.ngrok.io")
        print()
        url_input = input("Digite o endereço do servidor (IP ou URL ngrok): ")
    
    # Processa a URL/IP
    host, port, is_https = parse_url(url_input)
    
    # Se a porta foi fornecida como segundo argumento, substitui
    if len(sys.argv) > 2:
        try:
            port = int(sys.argv[2])
        except ValueError:
            print("Porta inválida. Usando a porta detectada automaticamente.")
    
    protocol = 'https' if is_https else 'http'
    print(f"\nTentando conectar ao servidor em {protocol}://{host}:{port}...")
    
    # Verifica se o servidor está online
    if check_server_health(host, port, is_https):
        # Obtém informações sobre o servidor
        get_server_info(host, port, is_https)
        
        while True:
            print("\n=== Enviar Mensagem ===")
            print("(Digite 'sair' para encerrar)")
            
            message = input("\nMensagem: ")
            
            if message.lower() == 'sair':
                print("Encerrando cliente.")
                break
            
            if message:
                send_message(host, message, port, is_https)
            else:
                print("Mensagem vazia. Tente novamente.")
    else:
        print("\nNão foi possível conectar ao servidor.")
        print("Verifique se:")
        print("1. O servidor está em execução")
        print("2. O endereço está correto")
        print("3. Você tem conexão com a internet (para URLs ngrok)")
        print("4. O túnel ngrok está ativo")
