from rich.console import Console

console = Console()

def obter_dados_usuario():
    nome = input("Qual e o seu nome: ")
    profissao = input("Qual a sua profissao: ")

    return nome, profissao

def verificar_permissao(nivel):
    if nivel >= 2:
        return True
    return False

console.print("[bold red] Sistema de Controle[/bold red] :rocket:")

nome_usuario, profissao_usuario = obter_dados_usuario()

nivel_fic = 2
acesso_liberadu = verificar_permissao(nivel_fic)

if acesso_liberadu:
    console.print(f"[bold red]Sucesso![/bold red] Usuario [white]{nome_usuario}[/white] ({profissao_usuario}) tem acesso.")
else:
    console.print("\n[bold red] broqueado fi[/bold red] acesso renegado, ninjas mais procurados do mundo")