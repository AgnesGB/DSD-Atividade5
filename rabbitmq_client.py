"""
Cliente remoto para o sistema RabbitMQ.
"""
import requests
import sys
import time
import json

def send_message(server_ip, message, priority=0, port=5000):
    """Envia uma mensagem para o servidor RabbitMQ."""
    try:
        url = f"http://{server_ip}:{port}/send"
        
        payload = {'message': message}
        if priority > 0:
            payload['priority'] = priority
            
        response = requests.post(url, json=payload, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Mensagem enviada com sucesso!")
            print(f"📊 Status: {result.get('status')}")
            print(f"🔥 Prioridade: {result.get('priority', 'normal')}")
            return True
        else:
            print(f"❌ Erro ao enviar mensagem: {response.status_code}")
            print(f"📝 Resposta: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Falha na conexão com o servidor: {e}")
        return False

def send_priority_message(server_ip, message, priority, port=5000):
    """Envia uma mensagem com prioridade alta."""
    try:
        url = f"http://{server_ip}:{port}/send/priority"
        
        payload = {
            'message': message,
            'priority': priority
        }
            
        response = requests.post(url, json=payload, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            print(f"🚀 Mensagem prioritária enviada!")
            print(f"📊 Status: {result.get('status')}")
            print(f"⭐ Prioridade: {result.get('priority')}")
            return True
        else:
            print(f"❌ Erro ao enviar mensagem prioritária: {response.status_code}")
            print(f"📝 Resposta: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Falha na conexão: {e}")
        return False

def check_server_health(server_ip, port=5000):
    """Verifica se o servidor RabbitMQ está online."""
    try:
        url = f"http://{server_ip}:{port}/health"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Servidor RabbitMQ online!")
            print(f"📊 Status: {result.get('status')}")
            
            queue_info = result.get('queue_info')
            if queue_info:
                print(f"📬 Mensagens na fila: {queue_info.get('messages', 'N/A')}")
                print(f"👥 Consumers ativos: {queue_info.get('consumers', 'N/A')}")
            
            return True
        else:
            print(f"❌ Servidor respondendo com erro: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Servidor offline ou inacessível: {e}")
        return False

def get_queue_info(server_ip, port=5000):
    """Obtém informações detalhadas da fila RabbitMQ."""
    try:
        url = f"http://{server_ip}:{port}/queue/info"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            info = response.json()
            print("\n📊 === Informações da Fila RabbitMQ ===")
            print(f"📋 Fila: {info.get('queue', 'N/A')}")
            print(f"📬 Mensagens aguardando: {info.get('messages', 'N/A')}")
            print(f"👥 Consumers conectados: {info.get('consumers', 'N/A')}")
            return True
        else:
            print(f"❌ Erro ao obter informações da fila: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Erro ao acessar informações da fila: {e}")
        return False

def get_server_info(server_ip, port=5000):
    """Obtém informações sobre o servidor RabbitMQ."""
    try:
        url = f"http://{server_ip}:{port}/info"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            info = response.json()
            print("\n🐰 === Informações do Servidor RabbitMQ ===")
            print(f"🏷️  Serviço: {info.get('service', 'N/A')}")
            print(f"📦 Versão: {info.get('version', 'N/A')}")
            print(f"🔧 Message Broker: {info.get('message_broker', 'N/A')}")
            print(f"📋 Fila: {info.get('queue', 'N/A')}")
            
            features = info.get('features', [])
            if features:
                print(f"⚡ Funcionalidades:")
                for feature in features:
                    print(f"   • {feature}")
            
            print(f"\n🌐 Endpoints disponíveis:")
            for endpoint, desc in info.get('endpoints', {}).items():
                print(f"   {endpoint}: {desc}")
            return True
        else:
            print(f"❌ Não foi possível obter informações do servidor: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Erro ao acessar informações do servidor: {e}")
        return False

if __name__ == "__main__":
    print("🐰 === Cliente RabbitMQ para Sistema de Mensageria ===\n")
    
    # Se o IP do servidor foi fornecido como argumento
    if len(sys.argv) > 1:
        server_ip = sys.argv[1]
    else:
        server_ip = input("🌐 Digite o endereço IP do servidor RabbitMQ: ")
    
    # Se a porta foi fornecida como segundo argumento
    if len(sys.argv) > 2:
        try:
            port = int(sys.argv[2])
        except ValueError:
            print("⚠️  Porta inválida. Usando a porta padrão 5000.")
            port = 5000
    else:
        port = 5000
    
    print(f"\n🔗 Tentando conectar ao servidor RabbitMQ em {server_ip}:{port}...")
    
    # Verifica se o servidor está online
    if check_server_health(server_ip, port):
        # Obtém informações sobre o servidor
        get_server_info(server_ip, port)
        get_queue_info(server_ip, port)
        
        while True:
            print("\n🐰 === Menu RabbitMQ ===")
            print("1. 📤 Enviar mensagem normal")
            print("2. 🚀 Enviar mensagem prioritária")
            print("3. 📊 Ver informações da fila")
            print("4. 🔄 Verificar status do servidor")
            print("5. ❌ Sair")
            
            choice = input("\n👉 Escolha uma opção: ")
            
            if choice == '1':
                message = input("\n📝 Digite sua mensagem: ")
                if message:
                    send_message(server_ip, message, port=port)
                else:
                    print("⚠️  Mensagem vazia!")
                    
            elif choice == '2':
                message = input("\n📝 Digite sua mensagem prioritária: ")
                if message:
                    try:
                        priority = int(input("⭐ Digite a prioridade (1-10): "))
                        if 1 <= priority <= 10:
                            send_priority_message(server_ip, message, priority, port)
                        else:
                            print("⚠️  Prioridade deve ser entre 1 e 10!")
                    except ValueError:
                        print("⚠️  Prioridade deve ser um número!")
                else:
                    print("⚠️  Mensagem vazia!")
                    
            elif choice == '3':
                get_queue_info(server_ip, port)
                
            elif choice == '4':
                check_server_health(server_ip, port)
                
            elif choice == '5':
                print("👋 Encerrando cliente RabbitMQ.")
                break
                
            else:
                print("⚠️  Opção inválida!")
    else:
        print("\n❌ Não foi possível conectar ao servidor RabbitMQ.")
        print("🔧 Verifique se:")
        print("1. O servidor está rodando (python rabbitmq_api_gateway.py)")
        print("2. O RabbitMQ está instalado e funcionando")
        print("3. O endereço IP está correto")
        print("4. A porta está correta e não está bloqueada")
        print("5. Os computadores estão na mesma rede")
