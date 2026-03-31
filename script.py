from telethon import TelegramClient, events
import asyncio
import smtplib
from email.message import EmailMessage

# ========================
# CONFIG
# ========================

api_id = 37464485
api_hash = "a5f89b93bef869399bf31c627fcd49ef"

email_user = "botst896@gmail.com"
email_pass = "oyhtoscuixifxdyx"  # 👈 sem espaços
email_to = "reis.samuel92@gmail.com"

# grupo (username sem https)
#grupo = "hacooportugal"
grup = None

# ========================
# CLIENT
# ========================

client = TelegramClient("session", api_id, api_hash)

print("Script iniciado...")

# ========================
# FUNÇÃO EMAIL
# ========================

def enviar_email(texto, imagens):
    try:
        msg = EmailMessage()
        msg["Subject"] = "Novo post - Telegram"
        msg["From"] = email_user
        msg["To"] = email_to
        msg.set_content(texto)

        # anexar imagens
        for img in imagens:
            with open(img, "rb") as f:
                msg.add_attachment(
                    f.read(),
                    maintype="image",
                    subtype="jpeg",
                    filename=img
                )

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(email_user, email_pass)
            server.send_message(msg)

        print("Email enviado!")

    except Exception as e:
        print("Erro ao enviar email:", e)

# ========================
# EVENTO
# ========================

#@client.on(events.NewMessage(chats=grupo))
@client.on(events.NewMessage)
async def handler(event):
    print("Mensagem recebida!")

    msg = event.message
    texto = msg.text or ""
    imagens = []

    if msg.photo:
        print("Imagem detectada")
        file = await msg.download_media()
        imagens.append(file)

    print("A enviar email...")
    enviar_email(texto, imagens)

# ========================
# START (fix python 3.14)
# ========================

async def main():
    await client.start()
    print("A correr...")
    await client.run_until_disconnected()

asyncio.run(main())
