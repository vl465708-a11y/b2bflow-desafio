import os
import logging
import requests

from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

log = logging.getLogger(__name__)
def get_contacts(limit: int = 3) -> list:
    url : str = os.environ["SUPABASE_URL"]
    key : str = os.environ["SUPABASE_KEY"]

    supabase: Client = create_client(url, key)
    
    response = (
        supabase.table("contacts")
        .select("*")
        .limit(limit)
        .execute()
    )
    
    contacts = response.data
    log.info(f"{len(contacts)} contato(s) encontrado(s) no banco de dados.")
    return contacts

def send_whatsapp(phone: str, name: str) -> bool:
    instance_id: str = os.environ["ZAPI_INSTANCE_ID"]
    token: str = os.environ["ZAPI_TOKEN"]
    client_token: str = os.environ["ZAPI_CLIENT_TOKEN"]

    url: str = f"https://api.z-api.io/instances/{instance_id}/token/{token}/send-text"

    headers: dict = {
        "Content-Type": "application/json",
        "Client-token": client_token
    }   

    payload = {
        "phone": phone,
        "message": f"Olá, {name} tudo bem com você?"
    }

    try: 
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        log.info(f"Mensagem enviada para {name} ({phone}) com sucesso.")
        return True
    except requests.exceptions.HTTPError as e:
        log.error(f"Erro HTTP ao enviar mensagem para {name} ({phone}): {e.response.status_code} - {e.response.text}")
    except requests.exceptions.RequestException as e:
        log.error(f"Erro de requisição ao enviar mensagem para {name} ({phone}): {e}") 
    return False

def main():
    log.info("Iniciando o envio de mensagens WhatsApp...")

    contacts = get_contacts(limit=3)
    if not contacts:
        log.warning("Nenhum contato encontrado para enviar mensagens.")
        return
    success_count = 0

    for contact in contacts:
        phone = contact.get("phone")
        name = contact.get("name")
        if not phone or not name:
            log.warning(f"Contato inválido: {contact}. Pulando...")
            continue
        if send_whatsapp(phone, name):
            success_count += 1
    log.info(f"Mensagens enviadas com sucesso para {success_count}/{len(contacts)} contato(s).")

if __name__ == "__main__":
    main()