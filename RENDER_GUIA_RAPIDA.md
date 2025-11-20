# 🚀 RENDER.COM - GUÍA RÁPIDA (5 MINUTOS)

La opción MÁS FÁCIL para hostear tu bot 24/7 GRATIS.

---

## ⭐ POR QUÉ RENDER.COM

✅ **750 horas GRATIS** al mes (más que suficiente)
✅ **MUY FÁCIL** - Deploy en 5 minutos
✅ **Deploy automático** desde GitHub
✅ **No necesita tarjeta** de crédito
⚠️ Se "duerme" después de 15 min sin uso, pero despierta solo cuando le envías mensaje (5-10 seg)

---

## 📋 PASOS (5 MINUTOS TOTAL)

### PASO 1: CREAR BOT EN TELEGRAM (si no lo hiciste)
```
1. Abre Telegram
2. Busca: @BotFather
3. Envía: /newbot
4. Sigue instrucciones
5. COPIA EL TOKEN
```

### PASO 2: SUBIR A GITHUB (3 min)
```
1. Ve a: github.com
2. Login o Sign Up
3. New repository
   - Nombre: mushroom-bot
   - Public
   - Create repository
4. Upload files (arrastra):
   ✓ bot_railway.py
   ✓ requirements.txt
   ✓ Procfile (opcional para Render)
5. Commit changes
```

### PASO 3: DEPLOY EN RENDER (2 min)
```
1. Ve a: https://render.com/
2. Sign Up (usa tu cuenta de GitHub)
3. Click: New → Web Service
4. Connect tu repositorio: mushroom-bot
5. Configuración:
   - Name: mushroom-bot
   - Environment: Python 3
   - Build Command: pip install -r requirements.txt
   - Start Command: python bot_railway.py
6. Plan: Free
7. Environment Variables → Add:
   - Key: TELEGRAM_BOT_TOKEN
   - Value: [pega tu token]
8. Create Web Service
9. Espera 2-3 minutos (descarga todo)
```

### PASO 4: VERIFICAR
```
1. Render → Dashboard → Ver tu servicio
2. Logs → Buscar: "✅ Bot iniciado"
3. Telegram → Busca tu bot → /start
4. ¡Funciona! 🎉
```

---

## 🎯 CONFIGURACIÓN EXACTA PARA RENDER

### Build Command:
```bash
pip install -r requirements.txt
```

### Start Command:
```bash
python bot_railway.py
```

### Environment Variables:
```
TELEGRAM_BOT_TOKEN = tu_token_de_botfather
```

---

## ⚠️ SOBRE EL "SLEEP" (DORMIRSE)

**¿Qué pasa?**
- Render duerme el bot después de 15 minutos sin actividad
- Es para ahorrar recursos en plan gratis

**¿Es un problema?**
- NO para bots de Telegram
- Cuando le envías un mensaje, despierta automáticamente
- Solo tarda 5-10 segundos la primera vez

**¿Cómo evitarlo? (opcional)**
Si quieres que NUNCA se duerma:

1. Ve a https://cron-job.org/ (gratis)
2. Create account
3. Create cronjob:
   - URL: https://tu-bot.onrender.com
   - Schedule: Every 10 minutes
4. Save

Esto hace "ping" cada 10 min y mantiene tu bot despierto.

**URL de tu bot:** La encuentras en Render → Settings → "tu-bot.onrender.com"

---

## 📊 LÍMITES DEL PLAN GRATIS

- **750 horas/mes:** Más que suficiente para un bot
- **512 MB RAM:** Suficiente para modelos medianos
- **Builds:** Ilimitados
- **Bandwidth:** 100 GB/mes

Tu bot consume ~300-400 horas/mes → GRATIS ✅

---

## 🔧 ACTUALIZAR EL BOT

Si cambias el código:

1. Edita archivo en GitHub
2. Commit changes
3. Render detecta cambio automáticamente
4. Redeploy automático (2-3 min)
5. ¡Listo!

---

## 🐛 PROBLEMAS COMUNES

### ❌ Build Failed
**Verifica:**
- Archivo se llama `requirements.txt` (no "requirements_railway.txt")
- Build command correcto: `pip install -r requirements.txt`

### ❌ Bot no responde
**Verifica:**
1. Render → Logs → Buscar errores
2. Environment Variable bien configurada
3. Token es correcto (copia de nuevo de @BotFather)

### ❌ "Application error"
**Solución:**
- Render → Logs → Copiar error
- Buscar error en Google
- O pregúntame el error específico

### ❌ Bot tarda en responder
**Normal:**
- Primera respuesta: 5-10 seg (está despertando)
- Respuestas siguientes: instantáneas
- Si quieres evitarlo, usa el truco de cron-job.org

---

## 💡 CONSEJOS

1. **Nombre del repo:** Usa minúsculas y guiones: `mushroom-bot`
2. **Environment variable:** Nunca subas el token a GitHub, siempre en Render
3. **Logs:** Revisa logs regularmente para ver si hay errores
4. **Backup:** Guarda copia local de tu código

---

## 🔄 MIGRAR A OTRO SERVICIO

Si después quieres cambiar a otro servicio (Railway, Fly.io, etc.):
- Tu código ya está en GitHub
- Solo conectas otro servicio
- Configuras la misma variable
- ¡Listo!

---

## ✅ CHECKLIST

Marca cuando completes:

- [ ] Creé bot con @BotFather
- [ ] Copié token
- [ ] Creé repo en GitHub
- [ ] Subí 3 archivos (bot_railway.py, requirements.txt, Procfile)
- [ ] Creé cuenta en Render
- [ ] Conecté GitHub a Render
- [ ] Configuré Build/Start commands
- [ ] Añadí TELEGRAM_BOT_TOKEN
- [ ] Vi "Success" en Render
- [ ] Bot responde en Telegram

Si todos ✅ → **¡Bot funcionando 24/7!** 🎉

---

## 📞 AYUDA

¿Problemas? Dime:
1. En qué paso estás
2. Qué error ves
3. Screenshot del error

Te ayudo inmediatamente.

---

**¡Render.com es la forma más fácil! 5 minutos y listo. 🚀**
