LIMITE = 5

arquivo = open("exemplo_auth.log", "r", encoding="utf-8")

falhas = 0
sucessos = 0
falhas_por_ip = {}

for linha in arquivo:
    if "Failed password" in linha:
        falhas += 1
        partes = linha.split()
        ip = partes[partes.index("from") + 1]
        if ip in falhas_por_ip:
            falhas_por_ip[ip] += 1
        else:
            falhas_por_ip[ip] = 1
    if "Accepted password" in linha:
        sucessos += 1

arquivo.close()
print("Tentativas de login com falha:", falhas)
print("Logins com sucesso:", sucessos)
print()
print("Falhas por IP (do maior para o menor):")
for ip, total in sorted(falhas_por_ip.items(), key=lambda item: item[1], reverse=True):
    if total >= LIMITE:
        print(ip, "->", total, "SUSPEITO")
    else:
        print(ip, "->", total)