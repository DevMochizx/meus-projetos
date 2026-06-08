from rich.console import Console

console = Console()

console.print("[bold yellow]=== SISTEMA DE CONTROLE DE ACESSO ===[/bold yellow]\n")

# Variáveis simulando dados de um usuário
usuario_ativo = True
nivel_acesso = 2  # Níveis: 1 = Comum, 2 = Gerente, 3 = Diretor

if usuario_ativo:
    if nivel_acesso >= 2:
        console.print("[bold green]ACESSO CONCEDIDO:[/bold green] Painel de Gerência Liberado.")
    else:
        console.print("[bold red]ACESSO NEGADO:[/bold red] Nível de acesso insuficiente.")
else:
    console.print("[bold red]ACESSO NEGADO:[/bold red] Usuário inativo no sistema.")