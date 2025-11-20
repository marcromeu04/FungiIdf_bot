# 🆓 GUÍA COMPLETA - TODAS LAS OPCIONES GRATUITAS PARA BOT 24/7

Esta guía te muestra TODAS las formas de hostear tu bot gratis.

---

## 🏆 RANKING DE OPCIONES (de más fácil a más difícil)

### 1. RENDER.COM ⭐⭐⭐ (MÁS RECOMENDADO)
**Dificultad:** ⭐☆☆☆☆ (Muy fácil)
**Gratis:** ✅ 750 horas/mes
**24/7 Real:** ⚠️ Se duerme después de 15 min, pero despierta solo

#### PASOS:
1. Ve a https://render.com/
2. Sign Up (con GitHub)
3. New → Web Service
4. Connect GitHub repo (tu mushroom-bot)
5. Configuración:
   - Name: `mushroom-bot`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python bot_railway.py`
6. Add Environment Variable:
   - Key: `TELEGRAM_BOT_TOKEN`
   - Value: tu_token
7. Create Web Service
8. ¡Listo! Espera 2-3 min

**Nota:** El bot se "duerme" si no recibe mensajes, pero cuando le mandas mensaje se despierta automáticamente (5-10 segundos de espera).

**Solución para mantenerlo despierto:**
- Usa cron-job.org para hacer ping cada 10 min (gratis)
- O simplemente déjalo dormir, despierta rápido

---

### 2. KOYEB ⭐⭐⭐ (ALTERNATIVA EXCELENTE)
**Dificultad:** ⭐☆☆☆☆ (Muy fácil)
**Gratis:** ✅ $5.50/mes crédito
**24/7 Real:** ✅ No se duerme

#### PASOS:
1. Ve a https://koyeb.com/
2. Sign Up (con GitHub)
3. Create App
4. Deployment method: GitHub
5. Selecciona tu repo
6. Builder: Dockerfile o Buildpack
7. Environment Variables:
   - `TELEGRAM_BOT_TOKEN` = tu_token
8. Deploy
9. ¡Listo!

**Ventaja:** No se duerme, funciona 24/7 real.

---

### 3. FLY.IO ⭐⭐⭐ (MEJOR PARA PRODUCCIÓN)
**Dificultad:** ⭐⭐☆☆☆ (Media, usa terminal)
**Gratis:** ✅ Plan Hobby para siempre
**24/7 Real:** ✅ Nunca se duerme

#### PASOS:

**A. Instalar Fly CLI:**
```bash
# Linux/Mac
curl -L https://fly.io/install.sh | sh

# Windows (PowerShell)
iwr https://fly.io/install.ps1 -useb | iex
```

**B. Autenticarse:**
```bash
fly auth signup
# O si ya tienes cuenta:
fly auth login
```

**C. En tu carpeta del proyecto:**
```bash
cd mushroom-bot
fly launch
```

Responde:
- App name: `mushroom-bot-tu-nombre`
- Region: Elige la más cercana
- Database: No
- Deploy: No (todavía)

**D. Configurar secreto:**
```bash
fly secrets set TELEGRAM_BOT_TOKEN="tu_token_aqui"
```

**E. Deploy:**
```bash
fly deploy
```

**F. Ver logs:**
```bash
fly logs
```

**Ventajas:**
- No se duerme NUNCA
- Gratis para siempre
- Muy confiable

---

### 4. RAILWAY.APP ⭐⭐⭐ (YA LO CONOCES)
**Dificultad:** ⭐☆☆☆☆
**Gratis:** ✅ $5/mes crédito
**24/7 Real:** ✅

Ya tienes la guía completa en RAILWAY_GUIDE.md

---

### 5. REPLIT ⭐⭐ (PARA TESTING)
**Dificultad:** ⭐☆☆☆☆ (MUY fácil)
**Gratis:** ✅ Totalmente gratis
**24/7 Real:** ❌ Se duerme después de 1 hora

#### PASOS:
1. Ve a https://replit.com/
2. Sign Up
3. Create Repl → Python
4. Sube tus archivos o copia código
5. Secrets (candado) → Add Secret:
   - Key: `TELEGRAM_BOT_TOKEN`
   - Value: tu_token
6. Run

**Mantenerlo vivo (truco):**
1. Ve a https://uptimerobot.com/ (gratis)
2. Add Monitor
3. URL: la URL de tu Repl
4. Interval: 5 minutos
5. Esto hace "ping" cada 5 min y mantiene tu bot vivo

**Limitación:** Solo 1GB storage, CPU limitado

---

### 6. ORACLE CLOUD (Always Free) ⭐⭐⭐⭐
**Dificultad:** ⭐⭐⭐⭐☆ (Avanzado)
**Gratis:** ✅ SIEMPRE GRATIS (para siempre)
**24/7 Real:** ✅ VM completa

Esta es la opción más potente pero requiere conocimientos de Linux.

#### PASOS (resumido):
1. Ve a https://cloud.oracle.com/
2. Sign Up (Always Free tier)
3. Create Compute Instance:
   - Shape: VM.Standard.E2.1.Micro (gratis)
   - Image: Ubuntu 22.04
4. SSH a la VM:
   ```bash
   ssh -i tu_key.pem ubuntu@ip_publica
   ```
5. Instalar Python y dependencias:
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip git
   git clone tu_repo
   cd mushroom-bot
   pip3 install -r requirements.txt
   ```
6. Configurar como servicio (systemd):
   ```bash
   sudo nano /etc/systemd/system/mushroom-bot.service
   ```
   
   Contenido:
   ```ini
   [Unit]
   Description=Mushroom Bot
   After=network.target

   [Service]
   Type=simple
   User=ubuntu
   WorkingDirectory=/home/ubuntu/mushroom-bot
   Environment="TELEGRAM_BOT_TOKEN=tu_token"
   ExecStart=/usr/bin/python3 bot_railway.py
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```
   
7. Activar:
   ```bash
   sudo systemctl enable mushroom-bot
   sudo systemctl start mushroom-bot
   sudo systemctl status mushroom-bot
   ```

**Ventajas:**
- VM completa gratis PARA SIEMPRE
- 1GB RAM, 50GB storage
- Control total
- Puedes hostear múltiples bots

**Desventajas:**
- Complejo para principiantes
- Requiere mantenimiento

---

### 7. PYTHONANYWHERE ⭐⭐
**Dificultad:** ⭐⭐☆☆☆
**Gratis:** ✅ Plan básico gratis
**24/7 Real:** ✅

#### PASOS:
1. Ve a https://www.pythonanywhere.com/
2. Create account (free)
3. Files → Upload: bot_railway.py, requirements.txt
4. Consoles → Bash
5. Instalar dependencias:
   ```bash
   pip3 install --user -r requirements.txt
   ```
6. Tasks → Create task:
   - Command: `python3 /home/tu_usuario/bot_railway.py`
   - Hour: every hour
   - Minute: 0

**Limitaciones:**
- Solo 512MB RAM (puede ser poco para modelos grandes)
- CPU lento
- No ideal para este bot (modelos pesados)

---

### 8. GLITCH ⭐⭐
**Dificultad:** ⭐☆☆☆☆
**Gratis:** ✅
**24/7 Real:** ❌ Se duerme mucho

Similar a Replit pero más limitado. No muy recomendado para producción.

---

## 📊 TABLA COMPARATIVA COMPLETA

| Servicio | Dificultad | Gratis | 24/7 | RAM | Storage | CPU | Recomendado |
|----------|------------|--------|------|-----|---------|-----|-------------|
| **Render** | ⭐ | ✅ | ⚠️ | 512MB | 1GB | Medio | ⭐⭐⭐ |
| **Koyeb** | ⭐ | ✅ | ✅ | 512MB | 2GB | Medio | ⭐⭐⭐ |
| **Fly.io** | ⭐⭐ | ✅ | ✅ | 256MB | 1GB | Bueno | ⭐⭐⭐ |
| **Railway** | ⭐ | $5/mes | ✅ | 512MB | 1GB | Bueno | ⭐⭐⭐ |
| **Replit** | ⭐ | ✅ | ❌ | 500MB | 1GB | Bajo | ⭐⭐ |
| **Oracle** | ⭐⭐⭐⭐ | ✅ | ✅ | 1GB+ | 50GB | Alto | ⭐⭐⭐⭐ |
| **PythonAnywhere** | ⭐⭐ | ✅ | ✅ | 512MB | 512MB | Bajo | ⭐ |

---

## 🎯 MIS RECOMENDACIONES SEGÚN TU CASO

### Si eres PRINCIPIANTE:
1. **Render.com** (lo más fácil)
2. **Koyeb** (alternativa)
3. **Railway** (si no te importa pagar $5 eventualmente)

### Si sabes un POCO de programación:
1. **Fly.io** (mejor opción técnica)
2. **Koyeb** (fácil y potente)
3. **Render** (backup)

### Si eres AVANZADO y quieres control total:
1. **Oracle Cloud** (VM gratis para siempre)
2. **DigitalOcean** ($4/mes, muy confiable)
3. **Linode** ($5/mes)

### Si solo quieres PROBAR rápido:
1. **Replit** (5 minutos)
2. **Google Colab** (mientras esté abierto)

---

## 💡 MI RECOMENDACIÓN PERSONAL

Para tu bot de setas, te sugiero:

**Opción 1 (más fácil):** RENDER.COM
- Sube a GitHub
- Deploy en 5 minutos
- Se "duerme" pero no importa (tu bot lo despierta)
- Gratis 750 horas/mes

**Opción 2 (mejor performance):** FLY.IO
- Un poco más técnico
- No se duerme nunca
- Gratis para siempre
- 15 minutos de setup

**Opción 3 (si quieres aprender):** ORACLE CLOUD
- VM completa gratis
- Control total
- Puedes hostear 10 bots si quieres
- Requiere tiempo de aprendizaje

---

## 🚀 ARCHIVOS NECESARIOS PARA CADA SERVICIO

Ya están en tu carpeta:

- `bot_railway.py` → Funciona en TODOS
- `requirements.txt` → Para todos
- `Procfile` → Para Railway
- `Dockerfile` → Para Fly.io, Koyeb
- `render.yaml` → Para Render.com (opcional)

---

## 🆘 ¿CUÁL ELEGIR?

**Responde:**
1. ¿Sabes usar terminal/consola?
   - Sí → Fly.io
   - No → Render.com

2. ¿Quieres 24/7 real sin interrupciones?
   - Sí → Fly.io o Koyeb
   - No me importa esperar 5-10 seg → Render

3. ¿Quieres aprender Linux?
   - Sí → Oracle Cloud
   - No → Render o Koyeb

4. ¿Tienes $5 al mes para Railway?
   - Sí → Railway (lo más fácil)
   - No → Render o Fly.io

---

## 📞 SOPORTE

Si tienes dudas sobre alguna opción específica, pregúntame y te doy la guía paso a paso completa.

---

**¡Elige la que prefieras y empieza! 🍄🤖**
