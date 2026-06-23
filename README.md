# b2bflow Challenge — WhatsApp Messaging

Lê contatos cadastrados no Supabase e envia mensagens personalizadas via WhatsApp usando a Z-API.

## Setup da tabela (Supabase)

No painel do Supabase, vá em **SQL Editor** e rode:

```sql
CREATE TABLE contacts (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT NOT NULL
);

INSERT INTO contacts (name, phone) VALUES
    ('Maria', '5511999990001'),
    ('João', '5511999990002'),
    ('Ana', '5511999990003');
```

## Variáveis de ambiente

Copie o `.env.example` e preencha com suas credenciais:

```bash
cp .env.example .env
```

| Variável | Onde encontrar |
|---|---|
| `SUPABASE_URL` | Supabase → Settings → API → Project URL |
| `SUPABASE_KEY` | Supabase → Settings → API → anon/public key |
| `ZAPI_INSTANCE_ID` | Z-API → Instâncias Web → ID |
| `ZAPI_TOKEN` | Z-API → Instâncias Web → Token |
| `ZAPI_CLIENT_TOKEN` | Z-API → Segurança → Token de segurança da conta |

## Como rodar

```bash
pip install -r requirements.txt
python main.py
```