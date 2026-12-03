arquivo = open("exemplo_auth.log", "r", encoding="utf-8")

falhas = 0
sucessos = 0
for linha in arquivo:
    if "Failed password" in linha:
        falhas += 1
    if "Accepted password" in linha:
        sucessos += 1

arquivo.close()
print("Tentativas de login com falha:", falhas)
print("Logins com sucesso:", sucessos)