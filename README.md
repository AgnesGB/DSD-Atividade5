# DSD-Atividade5: Sistema de Filas de Mensagens

Este projeto implementa um sistema simples de filas de mensagens usando Python com uma implementação própria de MOM (Message-Oriented Middleware).

## Estrutura

- `api_gateway.py`: API Gateway implementado com Flask
- `producer.py`: Processo publicador/produtor de mensagens
- `consumer.py`: Processo assinante/consumidor de mensagens
- `config.py`: Configurações do sistema
- `queue_manager.py`: Implementação do middleware de mensagens
- `test.py`: Script para testar o sistema

## Requisitos

- Python 3.6+
- Flask (para a API Gateway)

## Instalação

1. Clone o repositório:

```bash
git clone https://github.com/AgnesGB/DSD-Atividade5
cd DSD-Atividade5
```

2. Instale as dependências Python:

```bash
pip install -r requirements.txt
```

## Execução

### Método Recomendado: API Gateway com Consumidor Integrado

1. Execute a API gateway (que inicia o consumidor automaticamente):

```bash
python api_gateway.py
```

2. Envie mensagens usando o produtor direto:

```bash
python producer.py "Sua mensagem aqui"
```

3. Ou utilize a API via HTTP (usando curl, Postman ou qualquer cliente HTTP):

```bash
curl -X POST http://localhost:5000/send -H "Content-Type: application/json" -d "{\"message\": \"Sua mensagem aqui\"}"
```

### Método Alternativo: Executar Componentes Separadamente

1. Execute o consumidor em um terminal:

```bash
python consumer.py
```

2. Em outro terminal, execute o produtor:

```bash
python producer.py "Sua mensagem aqui"
```

## Acesso Remoto (de outros computadores)

Para permitir que outros computadores enviem mensagens para o seu servidor:

1. Certifique-se de que o servidor (onde a API Gateway está em execução) e os clientes estão na mesma rede.

2. Descubra o endereço IP do servidor:
   - Windows: Execute `ipconfig` em um terminal
   - Linux/macOS: Execute `ifconfig` ou `ip addr` em um terminal

3. Configure o firewall para permitir conexões na porta 5000:
   - Windows: Abra "Firewall do Windows com Segurança Avançada" e adicione uma regra de entrada para a porta 5000
   - Linux: Execute `sudo ufw allow 5000/tcp` (se estiver usando UFW)

4. Os clientes remotos podem enviar mensagens usando:

```bash
curl -X POST http://[IP-DO-SERVIDOR]:5000/send -H "Content-Type: application/json" -d "{\"message\": \"Mensagem do cliente remoto\"}"
```

5. Ou usando qualquer linguagem de programação com capacidade HTTP:

```python
# Python
import requests
requests.post('http://[IP-DO-SERVIDOR]:5000/send', json={'message': 'Mensagem do cliente'})
```

```javascript
// JavaScript
fetch('http://[IP-DO-SERVIDOR]:5000/send', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({message: 'Mensagem do cliente'})
});
```

## Endpoints da API

- `GET /health` - Verifica se a API está funcionando
- `GET /info` - Informações sobre a API e endpoints disponíveis
- `POST /send` - Envia uma mensagem para a fila
- `GET /consumer/status` - Verifica o status do consumidor
- `POST /consumer/start` - Inicia o processo consumidor (se não estiver rodando)

## Arquitetura do Sistema

O sistema implementa o padrão Publicador/Assinante (Pub/Sub) com os seguintes componentes:

1. **Middleware de Mensagens (queue_manager.py)**
   - Gerencia a fila de mensagens com persistência em arquivo
   - Permite que mensagens sobrevivam a reinicializações do sistema

2. **Produtor (producer.py)**
   - Envia mensagens para o middleware

3. **Consumidor (consumer.py)**
   - Processa mensagens recebidas do middleware

4. **API Gateway (api_gateway.py)**
   - Fornece uma interface HTTP REST para interagir com o sistema
   - Permite que clientes remotos enviem mensagens para a fila

## Exemplo de Fluxo de Mensagens

1. Um cliente remoto envia uma mensagem para `/send`
2. A API Gateway recebe a requisição e encaminha para o producer
3. O producer coloca a mensagem na fila gerenciada pelo queue_manager
4. O consumer detecta a nova mensagem e a processa

## Demonstração

Para uma demonstração rápida do sistema:

```bash
# Terminal 1: Inicie a API Gateway + consumer
python api_gateway.py

# Terminal 2: Execute o script de teste
python test.py

# Terminal 2: Mande uma mensagem direta pelo producer
python producer.py "Esta é uma mensagem de teste direta"  

# Terminal 2: Mande uma mensagem direta pela api
Invoke-RestMethod -Uri http://localhost:5000/send -Method Post -Body '{"message": "Mensagem enviada pela API"}' -ContentType "application/json" 

# Terminal 2: Mande uma mensagem por um cliente remoto
python remote_client.py localhost

```
```

Observe o Terminal 1 para ver as mensagens sendo processadas.
