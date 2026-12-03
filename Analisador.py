import sys
import csv

arquivo_log = "exemplo_auth.log"
limite = 5

if len(sys.argv) > 1:
    arquivo_log = sys.argv[1]
if len(sys.argv) > 2:
    limite = int(sys.argv[2])

falhas = 0
sucessos = 0
falhas_por_ip = {}

try:
    with open(arquivo_log, "r", encoding="utf-8") as arquivo:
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
except FileNotFoundError:
    print("Arquivo não encontrado:", arquivo_log)
    sys.exit(1)

print("Arquivo analisado:", arquivo_log)
print("Limite para suspeito:", limite)
print()
print("Tentativas de login com falha:", falhas)
print("Logins com sucesso:", sucessos)
print()

ranking = sorted(falhas_por_ip.items(), key=lambda item: item[1], reverse=True)

print("Falhas por IP (do maior para o menor):")
for ip, total in ranking:
    if total >= limite:
        print(ip, "->", total, "SUSPEITO")
    else:
        print(ip, "->", total)

with open("relatorio.csv", "w", newline="", encoding="utf-8") as saida:
    escritor = csv.writer(saida)
    escritor.writerow(["ip", "falhas", "status"])
    for ip, total in ranking:
        if total >= limite:
            status = "SUSPEITO"
        else:
            status = "normal"
        escritor.writerow([ip, total, status])

print()
print("Relatório salvo em relatorio.csv")