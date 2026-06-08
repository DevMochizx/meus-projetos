from rich.console import Console
from seg_u import obter_dados_usuario, verificar_permissao

console = Console()

console.print("[bold red][bold black] RENEGADOS MAIS PROCURADOS [/bold black][/bold red] :ninjas:\n")

nome_usuario, profissao_usuario = obter_dados_usuario()

nivel_f = 2
acessu_vaitomanu = verificar_permissao(nivel_f)

if acessu_vaitomanu:
    console.print(f"[bold green]SUCESSO![/bold green] Usuario [white]{nome_usuario}[/white] ({profissao_usuario}) tem acesso.")
else:
    console.print("\n[bold red] vai passar n, [/bold red]")