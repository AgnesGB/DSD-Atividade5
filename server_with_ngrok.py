"""
Servidor com túnel Ngrok - ideal para conectar pessoas através de firewalls
"""
from pyngrok import ngrok
import multiprocessing
import config
from producer import send_message
from consumer import start_consuming
from flask import Flask, request, jsonify
import time
import sys

app = Flask(__name__)
consumer_process = None

def start_consumer_process():
    """Inicia o processo consumidor em background."""
    global consumer_process
    if consumer_process is None or not consumer_process.is_alive():
        consumer_process = multiprocessing.Process(target=start_consuming)
        consumer_process.daemon = True
        consumer_process.start()
        return True
    return False

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({'status': 'ok', 'service': 'message-api-gateway'})

@app.route('/send', methods=['POST'])
def send():
    """Endpoint to send a message to the queue."""
    if not request.json or 'message' not in request.json:
        return jsonify({'error': 'No message provided'}), 400
    
    message = request.json['message']
    
    if send_message(message):
        return jsonify({'status': 'success', 'message': 'Message sent to queue'})
    else:
        return jsonify({'status': 'error', 'message': 'Failed to send message'}), 500

@app.route('/info', methods=['GET'])
def info():
    """Return information about the API Gateway."""
    return jsonify({
        'service': 'Message API Gateway (via Ngrok)',
        'version': '1.0',
        'endpoints': {
            '/health': 'Health check endpoint',
            '/send': 'Send a message to the queue (POST)',
            '/info': 'Information about this service'
        },
        'queue': config.QUEUE_NAME
    })

@app.route('/consumer/start', methods=['POST'])
def start_consumer():
    """Inicia o processo consumidor."""
    if start_consumer_process():
        return jsonify({'status': 'success', 'message': 'Consumer process started'})
    else:
        return jsonify({'status': 'info', 'message': 'Consumer process already running'})

@app.route('/consumer/status', methods=['GET'])
def consumer_status():
    """Verifica o status do consumidor."""
    if consumer_process and consumer_process.is_alive():
        return jsonify({'status': 'running'})
    else:
        return jsonify({'status': 'stopped'})

if __name__ == '__main__':
    print("🚀 Iniciando servidor com túnel Ngrok...")
    print("⚠️  IMPORTANTE: Você precisará criar uma conta gratuita no ngrok.com")
    print("📝 Depois execute: ngrok config add-authtoken SEU_TOKEN")
    print()
    
    # Inicia o consumidor
    print("📦 Iniciando o processo consumidor...")
    start_consumer_process()
    
    try:
        # Cria túnel ngrok na porta 5000
        print("🌐 Criando túnel público...")
        public_tunnel = ngrok.connect(config.API_PORT)
        ngrok_url = public_tunnel.public_url
        
        print("=" * 60)
        print("🎉 SERVIDOR DISPONÍVEL PUBLICAMENTE!")
        print(f"🔗 URL Pública: {ngrok_url}")
        print("=" * 60)
        print(f"💡 Para conectar de outro PC, use:")
        print(f"   python remote_client.py {ngrok_url.replace('http://', '').replace('https://', '')} 80")
        print("   (se for HTTPS, use porta 443)")
        print("=" * 60)
        print("📱 Compartilhe esta URL com seus colegas!")
        print()
        
        # Salva a URL em um arquivo para fácil acesso
        with open('ngrok_url.txt', 'w') as f:
            f.write(f"URL Pública: {ngrok_url}\n")
            f.write(f"Comando para conectar: python remote_client.py {ngrok_url.replace('http://', '').replace('https://', '')} 80\n")
        
        print("💾 URL salva em 'ngrok_url.txt'")
        print("🔄 Iniciando servidor Flask...")
        
        # Inicia o servidor Flask
        app.run(host='127.0.0.1', port=config.API_PORT)
        
    except Exception as e:
        print(f"❌ Erro ao criar túnel ngrok: {e}")
        print("\n🔧 Possíveis soluções:")
        print("1. Instale o ngrok: https://ngrok.com/download")
        print("2. Crie uma conta gratuita em: https://ngrok.com/")
        print("3. Configure seu token: ngrok config add-authtoken SEU_TOKEN")
        print("\n📖 Ou use uma das outras alternativas no README")
        sys.exit(1)
