from rich.console import Console
from rich.table import Table
from rich import print

console = Console()
tabela = Table()

tabela.add_column("Nome")
tabela.add_column("Profissão")


nome = input("Qual o seu nome: ")
profissao = input("Qual a sua profissão: ")

tabela.add_row(nome, profissao)

print("[bold green] TABELA DE CADASTRO [/bold green] :rocket:")
print(f"[bold red]Seja bem-vindo {nome} - {profissao}[/bold red]")
console.print(tabela)