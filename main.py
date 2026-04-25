print("iniciando main...")

from database import criar_tabela
print("database ok")

from scheduler import iniciar
print("scheduler ok")

def main():
    print("criando tabela...")
    criar_tabela()
    print("tabela ok")
    print("iniciando monitoramento...")
    iniciar()

if __name__ == "__main__":
    print("entrando no main...")
    main()