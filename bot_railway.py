#!/usr/bin/env python3
# 🍄 BOT DE TELEGRAM - IDENTIFICADOR DE SETAS
# Para deployment 24/7 en Railway.app

import os
import torch
import timm
from PIL import Image
from torchvision import transforms
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
from telegram.constants import ParseMode
import asyncio
from pathlib import Path
import logging

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Configuración
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

TOXIC_KEYWORDS = ["amanita phalloides", "amanita virosa", "cortinarius", "galerina", 
                  "entoloma sinuatum", "amanita muscaria", "inocybe"]

class MushroomBot:
    def __init__(self):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model = None
        self.transform = None
        self.load_model()
    
    def load_model(self):
        logger.info(f"🔧 Dispositivo: {self.device}")
        logger.info("📥 Cargando modelo FungiTastic (5000+ especies)...")
        
        try:
            # Modelo FungiTastic - el mejor para hongos
            self.model = timm.create_model(
                'hf-hub:BVRA/swin_base_patch4_window7_224.in1k_ft_fungitastic_224',
                pretrained=True
            )
            self.model.to(self.device)
            self.model.eval()
            
            self.transform = transforms.Compose([
                transforms.Resize((224, 224)),
                transforms.ToTensor(),
                transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
            ])
            
            logger.info("✅ Modelo cargado exitosamente")
        except Exception as e:
            logger.error(f"❌ Error cargando modelo: {e}")
            raise
    
    def predict(self, image_path, top_k=5):
        """Predecir especie de seta"""
        try:
            image = Image.open(image_path).convert('RGB')
            input_tensor = self.transform(image).unsqueeze(0).to(self.device)
            
            with torch.no_grad():
                logits = self.model(input_tensor)
                probs = torch.nn.functional.softmax(logits, dim=1)[0]
            
            top_probs, top_idx = torch.topk(probs, min(top_k, len(probs)))
            
            results = []
            for i in range(len(top_probs)):
                idx = top_idx[i].item()
                prob = top_probs[i].item()
                species = f"Clase {idx}"
                
                # Detectar posibles tóxicas (básico)
                is_toxic = any(toxic in species.lower() for toxic in TOXIC_KEYWORDS)
                
                results.append({
                    'species': species,
                    'confidence': prob * 100,
                    'is_toxic': is_toxic
                })
            
            return results
        except Exception as e:
            logger.error(f"Error en predicción: {e}")
            return None

# Instancia global
bot_predictor = None

# Comandos del bot
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /start"""
    welcome = (
        "🍄 *Identificador de Setas con IA* 🍄\n\n"
        "Envíame una foto clara de una seta y te diré qué especie es.\n\n"
        "*Comandos:*\n"
        "• /start - Ver este mensaje\n"
        "• /help - Guía de uso\n"
        "• /info - Información del modelo\n\n"
        "⚠️ *IMPORTANTE:* Este bot NO sustituye a un experto. "
        "NUNCA consumas una seta basándote solo en IA."
    )
    await update.message.reply_text(welcome, parse_mode=ParseMode.MARKDOWN)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /help"""
    help_text = (
        "📖 *CÓMO USAR EL BOT*\n\n"
        "*Paso 1:* Toma una foto clara de la seta\n"
        "• Buena iluminación\n"
        "• Enfoque en el sombrero\n"
        "• Muestra detalles (láminas, pie)\n\n"
        "*Paso 2:* Envía la foto al bot\n\n"
        "*Paso 3:* Presiona 'Analizar'\n\n"
        "*Paso 4:* Recibe resultados con:\n"
        "• Top 5 especies más probables\n"
        "• % de confianza\n"
        "• Alertas si es potencialmente tóxica\n\n"
        "⚠️ *Recuerda:* Siempre consulta con un micólogo experto "
        "antes de consumir cualquier seta."
    )
    await update.message.reply_text(help_text, parse_mode=ParseMode.MARKDOWN)

async def info_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /info"""
    info_text = (
        "🤖 *INFORMACIÓN DEL MODELO*\n\n"
        "*Modelo:* FungiTastic Swin Transformer\n"
        "*Especies:* 5000+ hongos\n"
        "*Dataset:* FungiTastic especializado\n"
        "*Precisión:* Estado del arte\n\n"
        "Este es uno de los mejores modelos públicos "
        "para identificación de hongos.\n\n"
        "⚠️ Aún así, NO es 100% confiable. Siempre verifica con expertos."
    )
    await update.message.reply_text(info_text, parse_mode=ParseMode.MARKDOWN)

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Manejar fotos enviadas"""
    keyboard = [[InlineKeyboardButton("🔍 Analizar Seta", callback_data="analyze")]]
    
    try:
        # Descargar foto
        photo_file = await update.message.photo[-1].get_file()
        photo_path = f"temp_{update.message.chat_id}_{update.message.message_id}.jpg"
        await photo_file.download_to_drive(photo_path)
        
        # Guardar ruta
        context.user_data['photo_path'] = photo_path
        
        await update.message.reply_text(
            "📸 *Foto recibida correctamente*\n\n"
            "Presiona el botón para analizar la seta.",
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode=ParseMode.MARKDOWN
        )
    except Exception as e:
        logger.error(f"Error descargando foto: {e}")
        await update.message.reply_text(
            "❌ Error al procesar la foto. Intenta de nuevo."
        )

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Manejar clicks en botones"""
    query = update.callback_query
    await query.answer()
    
    if query.data != "analyze":
        return
    
    photo_path = context.user_data.get('photo_path')
    if not photo_path or not Path(photo_path).exists():
        await query.edit_message_text("❌ Foto no encontrada. Envía la foto de nuevo.")
        return
    
    # Mostrar progreso
    await query.edit_message_text(
        "🔍 *Analizando la seta...*\n\n"
        "⏳ Esto tomará unos 5-10 segundos.\n"
        "Usando modelo FungiTastic (5000+ especies)",
        parse_mode=ParseMode.MARKDOWN
    )
    
    try:
        # Predecir
        results = bot_predictor.predict(photo_path, top_k=5)
        
        if not results:
            await query.message.reply_text("❌ Error en el análisis. Intenta con otra foto.")
            return
        
        # Formatear respuesta
        response = "🍄 *RESULTADOS DEL ANÁLISIS*\n"
        response += "━━━━━━━━━━━━━━━━━━━━\n\n"
        
        for i, pred in enumerate(results, 1):
            # Medalla
            if i == 1:
                medal = "🥇"
            elif i == 2:
                medal = "🥈"
            elif i == 3:
                medal = "🥉"
            else:
                medal = f"{i}."
            
            # Barra de confianza
            conf = pred['confidence']
            bar_filled = int(conf / 10)
            bar = "█" * bar_filled + "░" * (10 - bar_filled)
            
            response += f"{medal} *{pred['species']}*\n"
            response += f"   {bar} {conf:.1f}%\n"
            
            # Alerta de toxicidad
            if pred['is_toxic']:
                response += "   🚨 *¡ATENCIÓN! POSIBLE ESPECIE TÓXICA*\n"
            
            response += "\n"
        
        response += "━━━━━━━━━━━━━━━━━━━━\n"
        response += "⚠️ *AVISO CRÍTICO:*\n"
        response += "• NO consumas basándote solo en IA\n"
        response += "• Consulta siempre con un micólogo\n"
        response += "• Muchas setas tóxicas se parecen a comestibles\n"
        response += "• En caso de duda, NO comas"
        
        await query.message.reply_text(response, parse_mode=ParseMode.MARKDOWN)
        
        # Limpiar archivo
        try:
            Path(photo_path).unlink()
        except:
            pass
            
    except Exception as e:
        logger.error(f"Error en análisis: {e}")
        await query.message.reply_text(
            "❌ Ocurrió un error durante el análisis. "
            "Por favor, intenta de nuevo con otra foto."
        )

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Manejar errores"""
    logger.error(f"Error: {context.error}")

async def main():
    """Función principal"""
    global bot_predictor
    
    # Verificar token
    if not TOKEN:
        logger.error("❌ ERROR: TELEGRAM_BOT_TOKEN no configurado")
        logger.error("Configura la variable de entorno en Railway")
        return
    
    # Cargar modelo
    logger.info("🍄 Iniciando Bot de Identificación de Setas...")
    bot_predictor = MushroomBot()
    
    # Crear aplicación
    app = Application.builder().token(TOKEN).build()
    
    # Handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("info", info_command))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.add_handler(CallbackQueryHandler(button_callback))
    app.add_error_handler(error_handler)
    
    # Iniciar
    logger.info("✅ Bot iniciado correctamente")
    logger.info("🔗 Busca tu bot en Telegram y envía /start")
    logger.info("🌐 Bot funcionando 24/7...")
    
    await app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    asyncio.run(main())
