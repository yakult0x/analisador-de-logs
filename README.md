# Analisador de Logs

Script em Python que lê um log de autenticação SSH (formato `auth.log` do Linux), conta os logins com falha e com sucesso e aponta os IPs com cara de ataque de força bruta.

## Como rodar

Precisa de Python 3.

```
python Analisador.py
```

O script lê o arquivo `exemplo_auth.log`, que fica na mesma pasta. Os IPs do exemplo são de faixas reservadas para documentação e não pertencem a ninguém.

## Exemplo de saída

```
Tentativas de login com falha: 9
Logins com sucesso: 1

Falhas por IP (do maior para o menor):
198.51.100.99 -> 5 SUSPEITO
203.0.113.45 -> 3
198.51.100.7 -> 1
```

Um IP vira SUSPEITO quando tem 5 falhas ou mais. O limite fica na variável `LIMITE`, no começo do código.



## Próximos passos

- Receber o arquivo e o limite pela linha de comando
- Salvar o relatório em CSV
- Detectar muitas falhas em pouco tempo, e não só no total
