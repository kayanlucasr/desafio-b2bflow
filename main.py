from services.supabase_service import buscar_contatos
from services.zapi_service import enviar_mensagem

def main():
    contatos = buscar_contatos()

    if not contatos:
        print("Nenhum contato encontrado.")
        return

    for contato in contatos:
        nome = contato["nome"]
        telefone = contato["telefone"]

        mensagem = f"Olá, {nome} tudo bem com você?"

        try:
            status, resposta = enviar_mensagem(telefone, mensagem)
            print(f"{nome} -> enviado com sucesso ({status})")
        except Exception as e:
            print(f"Erro ao enviar para {nome}: {e}")

if __name__ == "__main__":
    main()