"""
Script de teste para o sistema de filas de mensagens Python.
"""
import requests
import time
import sys
import multiprocessing
import os

# Garantir que os módulos do projeto estejam acessíveis
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from producer import send_message
from queue_manager import message_queue

def test_direct_messaging():
    """Teste de envio direto de mensagens."""
    print("\n=== Teste de Mensagens Diretas ===")
    
    # Envie algumas mensagens diretamente
    messages = [
        "Mensagem de teste 1",
        "Esta é a segunda mensagem de teste",
        "Terceira mensagem de teste com conteúdo maior"
    ]
    
    for msg in messages:
        print(f"\nEnviando: '{msg}'")
        send_message(msg)
        time.sleep(0.5)  # Pausa breve entre mensagens

def test_api_gateway():
    """Teste de envio de mensagens através da API Gateway."""
    print("\n=== Teste da API Gateway ===")
    
    # Verifique se a API está em execução
    try:
        health_response = requests.get('http://localhost:5000/health', timeout=2)
        print(f"Status da API Gateway: {health_response.json()}")
    except Exception as e:
        print(f"Erro: A API Gateway não está respondendo: {e}")
        print("Certifique-se de que a API Gateway está em execução: python api_gateway.py")
        return False
    
    # Teste enviando uma mensagem
    try:
        message = "Mensagem enviada via API Gateway"
        print(f"\nEnviando via API: '{message}'")
        response = requests.post(
            'http://localhost:5000/send',
            json={'message': message},
            timeout=2
        )
        print(f"Resposta da API: {response.json()}")
        return True
    except Exception as e:
        print(f"Erro ao enviar mensagem via API: {e}")
        return False

def print_instructions():
    """Exibe instruções para executar o teste."""
    print("\n=== Sistema de Filas de Mensagens - Teste ===")
    print("\nComo executar este teste:")
    print("1. Inicie a API Gateway (que iniciará o consumidor automaticamente):")
    print("   python api_gateway.py")
    print("2. Execute este script de teste em outro terminal:")
    print("   python test.py")
    
    print("\nEste script vai:")
    print("- Enviar mensagens diretamente via producer")
    print("- Enviar mensagens através da API Gateway")
    print("- As mensagens devem ser processadas pelo consumer (verifique o terminal da API Gateway)")
    
    print("\nPara testar o acesso remoto:")
    print("1. Execute a API Gateway neste computador (servidor)")
    print("2. Copie o arquivo remote_client.py para outro computador na mesma rede")
    print("3. No outro computador, execute:")
    print("   python remote_client.py <IP-DO-SERVIDOR>")
    print("   (Substitua <IP-DO-SERVIDOR> pelo IP deste computador)")

if __name__ == "__main__":
    print("=== Teste do Sistema de Filas de Mensagens ===\n")
    print_instructions()
    
    # Pergunta se devemos prosseguir
    proceed = input("\nDeseja prosseguir com o teste? (s/n): ")
    if proceed.lower() != 's':
        print("Teste abortado.")
        sys.exit(0)
    
    # Teste do produtor diretamente
    test_direct_messaging()
    
    # Teste via API Gateway
    print("\nAguardando antes de testar a API Gateway...")
    time.sleep(2)
    test_api_gateway()
    
    print("\n=== Teste Concluído ===")
    print("Verifique o terminal da API Gateway para confirmar o processamento das mensagens.")
