import imaplib
import getpass

IMAP_SERVER = "imap.gmail.com"

# Pedimos o email e a Senha de App para o usuário
user_email = input("Digite seu e-mail: ")
# getpass.getpass mostra uma mensagem e esconde o que é digitado
app_password = getpass.getpass("Cole aqui a sua Senha de App de 16 letras: ")

print("Conectando ao servidor...")

# 1. Inicia uma conexão segura (SSL) com o servidor
mail = imaplib.IMAP4_SSL(IMAP_SERVER)

# 2. Tenta fazer o login com as credenciais fornecidas
try:
    mail.login(user_email, app_password)
    print("Login realizado com sucesso!")
    
    # 3. É uma boa prática sempre fazer logout ao final
    mail.logout()
    print("Desconectado.")
    
except imaplib.IMAP4.error as e:
    print(f"Erro no login: {e}")