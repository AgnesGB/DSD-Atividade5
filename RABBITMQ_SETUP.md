# 🐰 **Sistema de Mensageria com RabbitMQ**

## 📋 **O que foi implementado**

Agora você tem uma versão completa do sistema usando **RabbitMQ** como Message-Oriented Middleware (MOM)!

---

## 🏗️ **Arquivos RabbitMQ Criados**

### **📁 Novos Arquivos:**
- ✅ `rabbitmq_api_gateway.py` - Servidor Flask + RabbitMQ
- ✅ `rabbitmq_producer.py` - Produtor de mensagens
- ✅ `rabbitmq_consumer.py` - Consumidor de mensagens  
- ✅ `rabbitmq_client.py` - Cliente HTTP avançado
- ✅ `requirements.txt` - Atualizado com `pika` (driver RabbitMQ)

---

## 🔧 **Instalação do RabbitMQ**

### **Windows (Recomendado):**
1. **Instale Erlang**: https://www.erlang.org/downloads
2. **Instale RabbitMQ**: https://www.rabbitmq.com/install-windows.html
3. **Inicie o serviço**:
   ```powershell
   # Como administrador
   rabbitmq-service start
   ```

### **Docker (Mais Fácil):**
```bash
# Instala e roda RabbitMQ com interface web
docker run -d --name rabbitmq \
  -p 5672:5672 \
  -p 15672:15672 \
  rabbitmq:3-management

# Acesse: http://localhost:15672
# User: guest / Password: guest
```

### **Ubuntu/Linux:**
```bash
sudo apt-get update
sudo apt-get install rabbitmq-server
sudo systemctl start rabbitmq-server
sudo systemctl enable rabbitmq-server
```

---

## 🚀 **Como Usar o Sistema RabbitMQ**

### **1️⃣ Instalar Dependências Python:**
```bash
pip install -r requirements.txt
```

### **2️⃣ Verificar se RabbitMQ está rodando:**
```bash
# Teste de conexão
python rabbitmq_consumer.py --info
```

### **3️⃣ Iniciar o Servidor:**
```bash
python rabbitmq_api_gateway.py
```

### **4️⃣ Conectar Clientes:**
```bash
# Cliente na mesma máquina
python rabbitmq_client.py 127.0.0.1

# Cliente em outra máquina
python rabbitmq_client.py IP_DO_SERVIDOR
```

---

## 🌟 **Funcionalidades do RabbitMQ Implementadas**

### **✅ Mensagens Persistentes**
- Mensagens não se perdem se o servidor reiniciar
- Armazenamento em disco do RabbitMQ

### **✅ Sistema de Prioridades**
- Mensagens com prioridade 1-10
- Mensagens mais importantes são processadas primeiro

### **✅ Acknowledgments**
- Confirmação de processamento
- Reprocessamento automático em caso de falha

### **✅ Informações em Tempo Real**
- Quantidade de mensagens na fila
- Número de consumers ativos
- Estatísticas detalhadas

### **✅ Interface Web (RabbitMQ Management)**
- Acesse: http://localhost:15672
- Monitore filas, exchanges, consumers
- User: guest / Password: guest

---

## 📡 **Endpoints da API RabbitMQ**

| Endpoint | Método | Descrição |
|----------|--------|-----------|
| `/health` | GET | Status + info da fila |
| `/send` | POST | Enviar mensagem normal |
| `/send/priority` | POST | Enviar mensagem prioritária |
| `/queue/info` | GET | Estatísticas da fila |
| `/consumer/start` | POST | Iniciar consumer |
| `/consumer/status` | GET | Status do consumer |
| `/info` | GET | Informações do sistema |

---

## 🔄 **Exemplo de Uso Completo**

### **Enviar Mensagem Normal:**
```bash
curl -X POST http://localhost:5000/send \
  -H "Content-Type: application/json" \
  -d '{"message": "Olá RabbitMQ!"}'
```

### **Enviar Mensagem Prioritária:**
```bash
curl -X POST http://localhost:5000/send/priority \
  -H "Content-Type: application/json" \
  -d '{"message": "Mensagem urgente!", "priority": 8}'
```

### **Ver Informações da Fila:**
```bash
curl http://localhost:5000/queue/info
```

---

## 🔍 **Comparação: Sistema Anterior vs RabbitMQ**

| Funcionalidade | Sistema Anterior | RabbitMQ |
|----------------|------------------|----------|
| **Persistência** | ❌ Apenas em memória | ✅ Disco + Memória |
| **Confiabilidade** | ❌ Mensagens podem se perder | ✅ Acknowledgments |
| **Escalabilidade** | ❌ Limitado a um processo | ✅ Múltiplos consumers |
| **Prioridades** | ❌ Não suportado | ✅ Prioridade 1-10 |
| **Monitoramento** | ❌ Básico | ✅ Interface web completa |
| **Clustering** | ❌ Não suportado | ✅ Cluster RabbitMQ |
| **Padrões** | ❌ Implementação própria | ✅ AMQP padrão |

---

## 🎯 **Vantagens do RabbitMQ**

### **🔒 Confiabilidade:**
- Mensagens persistem em disco
- Reprocessamento automático em falhas
- Confirmações de entrega

### **⚡ Performance:**
- Milhares de mensagens por segundo
- Balanceamento automático de carga
- Otimizações internas

### **📊 Monitoramento:**
- Interface web rica
- Métricas em tempo real
- Alertas e logs

### **🔧 Flexibilidade:**
- Múltiplos padrões de mensageria
- Roteamento avançado
- Plugins extensíveis

---

## 🐛 **Troubleshooting**

### **Erro "Connection refused":**
```bash
# Verifique se RabbitMQ está rodando
sudo systemctl status rabbitmq-server

# Ou no Windows
net start RabbitMQ
```

### **Erro "No module named 'pika'":**
```bash
pip install pika
```

### **Interface web não abre:**
```bash
# Habilite o plugin de management
rabbitmq-plugins enable rabbitmq_management
```

### **Permissões negadas:**
```bash
# Crie usuário RabbitMQ
sudo rabbitmqctl add_user admin password
sudo rabbitmqctl set_user_tags admin administrator
```

---

## 🚀 **Próximos Passos**

1. **Teste o sistema básico** com localhost
2. **Configure rede** para conectar múltiplos PCs
3. **Use ngrok** se precisar contornar firewall
4. **Monitore via interface web** (localhost:15672)
5. **Explore recursos avançados** (clustering, exchanges)

**Agora você tem um sistema MOM profissional com RabbitMQ!** 🎉
