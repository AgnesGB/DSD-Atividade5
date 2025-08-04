# 🚀 Como Conectar Pessoas SEM Mexer no Firewall

## 📋 **Problema**: PCs da faculdade não permitem alterações no firewall

## ✅ **Soluções Disponíveis**

### **1. Ngrok (RECOMENDADO) 🌟**
**Melhor opção para ambientes restritivos como faculdades**

#### Passo a passo:
1. **Instale o ngrok**: https://ngrok.com/download
2. **Crie conta gratuita**: https://ngrok.com/
3. **Configure o token**:
   ```bash
   ngrok config add-authtoken SEU_TOKEN_AQUI
   ```
4. **Execute o servidor com ngrok**:
   ```bash
   python server_with_ngrok.py
   ```
5. **Compartilhe a URL** que aparecerá na tela
6. **Outros se conectam usando**:
   ```bash
   python ngrok_client.py URL_NGROK_AQUI
   ```

**Exemplo**:
```bash
# Servidor mostra: https://abc123.ngrok.io
# Cliente usa:
python ngrok_client.py abc123.ngrok.io
```

---

### **2. Mesma Máquina (Local)**
Se estão trabalhando no mesmo PC:

```bash
# Terminal 1 - Servidor
python api_gateway.py

# Terminal 2 - Cliente
python remote_client.py 127.0.0.1
```

---

### **3. Hotspot WiFi**
Se um PC pode criar hotspot:

1. **PC A** cria hotspot WiFi
2. **PC B** conecta no hotspot
3. **PC A** roda: `python api_gateway.py`
4. **PC A** descobre seu IP: `ipconfig` (Windows)
5. **PC B** conecta: `python remote_client.py IP_DO_PC_A`

---

### **4. Cabo de Rede Direto**
Conectar PCs diretamente via cabo Ethernet:

1. Conecte cabo entre os PCs
2. Configure IPs estáticos:
   - **PC A**: 192.168.1.1
   - **PC B**: 192.168.1.2
3. **PC A**: `python api_gateway.py`
4. **PC B**: `python remote_client.py 192.168.1.1`

---

### **5. Serviços Online Gratuitos**

#### **Serveo** (alternativa ao ngrok):
```bash
# No PC servidor
ssh -R 80:localhost:5000 serveo.net
# Retorna uma URL pública
```

#### **LocalTunnel**:
```bash
npm install -g localtunnel
lt --port 5000
```

---

## 🎯 **Recomendação para Faculdade**

**Use o Ngrok!** É especificamente feito para contornar firewalls e funciona perfeitamente em ambientes restritivos.

### Vantagens do Ngrok:
- ✅ Não precisa mexer no firewall
- ✅ Funciona através de NAT/proxy
- ✅ URL pública temporária
- ✅ Fácil de usar
- ✅ Gratuito para uso básico

---

## 📱 **Testando a Conexão**

### Usando arquivo ngrok_url.txt:
Quando você rodar `server_with_ngrok.py`, ele criará um arquivo `ngrok_url.txt` com as informações de conexão para compartilhar facilmente.

### Verificação manual:
```bash
# Teste se está funcionando
curl http://URL_NGROK/health
```

---

## 🔧 **Troubleshooting**

### Erro "Connection refused":
- ✅ Servidor está rodando?
- ✅ IP/URL está correto?
- ✅ Porta está correta?

### Erro ngrok "tunnel not found":
- ✅ Token configurado?
- ✅ Conta ngrok criada?
- ✅ Internet funcionando?

### Erro "timeout":
- ✅ Firewall bloqueando?
- ✅ Antivírus bloqueando?
- ✅ Conexão de rede estável?

---

## 📞 **Suporte**

Se nada funcionar, tente na seguinte ordem:
1. 🔥 **Ngrok** (mais provável de funcionar)
2. 📱 **Hotspot WiFi**
3. 🔌 **Cabo direto**
4. 💻 **Mesma máquina**
