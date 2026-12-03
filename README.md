# Analisador de Logs

Script em Python que lê um log de autenticação SSH (formato `auth.log` do Linux), conta os logins com falha e com sucesso e aponta os IPs com cara de ataque de força bruta.

## Como rodar

Precisa de Python 3.

```
python Analisador.py [arquivo] [limite]
```

- `arquivo`: o log a analisar (padrão: `exemplo_auth.log`)
- `limite`: quantas falhas fazem um IP virar SUSPEITO (padrão: 5)

Exemplo:

```
python Analisador.py exemplo_auth.log 3
```

Os IPs do `exemplo_auth.log` são de faixas reservadas para documentação e não pertencem a ninguém.

## Exemplo de saída

```
Arquivo analisado: exemplo_auth.log
Limite para suspeito: 3

Tentativas de login com falha: 9
Logins com sucesso: 1

Falhas por IP (do maior para o menor):
198.51.100.99 -> 5 SUSPEITO
203.0.113.45 -> 3 SUSPEITO
198.51.100.7 -> 1

Relatório salvo em relatorio.csv
```

Se o arquivo não existir, o script avisa e encerra:

```
Arquivo não encontrado: nao_existe.log
```

## Relatório CSV

A cada execução o script gera o `relatorio.csv`, que abre no Excel:

```
ip,falhas,status
198.51.100.99,5,SUSPEITO
203.0.113.45,3,SUSPEITO
198.51.100.7,1,normal
```

## Próximos passos

- Detectar muitas falhas em pouco tempo, e não só no total
- Ler outros formatos de log, como os eventos de login do Windows
