#Nome do programador: Arthur da Silva Pinheiro
#Nome do produto de software: Gerenciador de estoque
#Bibliotecas
import os
from tabulate import tabulate 
import pandas as pd
import questionary
from questionary import Separator
#os.system("cls")        (Comando para limpar o terminal)
#Variáveis
encerrar=False
Tit=r"""░██████████               ░██                                                
░██                       ░██                                                
░██          ░███████  ░████████  ░███████   ░████████ ░██    ░██  ░███████  
░█████████  ░██           ░██    ░██    ░██ ░██    ░██ ░██    ░██ ░██    ░██ 
░██          ░███████     ░██    ░██    ░██ ░██    ░██ ░██    ░██ ░█████████ 
░██                ░██    ░██    ░██    ░██ ░██   ░███ ░██   ░███ ░██        
░██████████  ░███████      ░████  ░███████   ░█████░██  ░█████░██  ░███████  
                                                   ░██                       
                                                   ░██                       
                                                                             """#Variável título principal
lin_tit="="*170
estoque=[]#Variável de estoque 
#Cabeçalho
print(lin_tit)
print(Tit)
print(lin_tit)
input("Aperte enter para começar")
#Extração do banco de dados
with open("Estoque.txt", "r", encoding="utf-8") as produtos: #Variável que significará o banco de dados 
    for linha in produtos:
        dados=linha.strip().split(",")
        produto={ #Variável que guardará as informações dos produtos
            "id": dados[0],
            "nome": dados[1],
            "categoria": dados[2],
            "quantidade": int(dados[3]),
            "preço": float(dados[4])
        }
        estoque.append(produto)
while True: #Estrutura de repetição
    #Menu
    opt=questionary.select(#Questionário
    "========Escolha uma opção========",
    choices=[#OBS: Cada X significa que essa função já foi codificada
        "[]Adicionar um produto",#X
        "[]Remover um produto",#X
        "[]Alterar um produto",# REVISAR!!!!!!
        "[]Checar estoque",#X
        "[]Encerrar programa",#X
        Separator("================================")
    ]
    ).ask()
    if opt=="[]Encerrar programa":
        os.system("cls")
        break
    elif opt=="[]Adicionar um produto":
        os.system("cls")
        while True:#Validação do ID
            id=str(input("Insira o ID do produto: "))
            if any(produto["id"]==id for produto in estoque):
                print(f"Esse ID já foi cadastrado, digite o número cujo qual possui uma unidade a mais que o {estoque[-1] ["id"]} ")
                input("Aperte enter para tentar novamente")
            else:break
        cancelar=False
        while True:#Validação do nome
            nome=str(input("Insira o nome do produto: "))
            if any(produto["nome"]==nome for produto in estoque):
                print("Esse produto já tem cadastro.")
                sn=questionary.select(#Questionário
               "O senhor deseja cadastrar outro produto ? ",
               choices=[
                   "[]Sim",
                   "[]Não"
               ] 
                ).ask()
                if sn=="[]Sim":
                    os.system("cls")
                    continue
                else:
                    os.system("cls")
                    cancelar=True  
                    break  
            else:break
        if cancelar:
            continue
        cate=str(input("Insira a categoria do produto: ")) #Mudar para o método questionary
        #Validação de dados numéricos
        try:
            quant=int(input("Insira a quantidade desse produto no estoque: "))
            pre=float(input("Insira o valor da unidade desse produto: "))
        #Caso dê erro
        except ValueError:
            os.system("cls")
            print("O senhor inseriu um valor inválido para a quantidade ou para o preço")
            sn=questionary.select(#Questionário
               "O senhor deseja tentar novamente ? ",
               choices=[
                   "[]Sim",
                   "[]Não"
               ] 
            ).ask()
            if sn=="[]Sim":
                os.system("cls")
                continue
            else:
                os.system("cls")
                break
        #Caso não dê erro
        else:
            #Não podemos aceitar valores negativos, por isso esse if foi feito 
            os.system("cls")
            if quant<0 or pre<0:
                print("O senhor inseriu um valor inválido para a quantidade ou para o preço")
                sn=questionary.select(#Questionário
               "O senhor deseja tentar novamente ? ",
               choices=[
                   "[]Sim",
                   "[]Não"
               ] 
                ).ask()
                if sn=="[]Sim":
                    os.system("cls")
                    continue
                else:
                    os.system("cls")
                    break
            produto={
                "id": id,
                "nome": nome,
                "categoria": cate,
                "quantidade": quant,
                "preço": pre
            }
            #Adicionar na lista
            estoque.append(produto)
            #Salvar no txt
            with open("Estoque.txt", "a" , encoding="utf-8") as produtos:
                produtos.write(
                    f" {id},{nome},{cate},{quant},{pre}\n"
                )
            os.system("cls")
            print("produto adicionado e salvo.")
            sn=questionary.select(#Questionário
                "O senhor deseja fazer mais algum processo ou prefere encerrar o programa por aqui ?",
                choices=[
                    "[]Fazer outro processo",
                    "[]Encerrar o programa"
                ]
            ).ask()
            if sn=="[]Fazer outro processo":
                os.system("cls")
                continue
            else:
                os.system("cls")
                break
    elif opt=="[]Remover um produto":
        os.system("cls")
        id_remover=str(input("Insira o ID do item que o senhor deseja descadastrar do estoque: "))#Variável do produto que queremos remover
        produto_encontrado=False #Variável de controle para chegar no if not produto encontrado
        for produto in estoque:#Estrutura de repetição para criar fazer a variável produto que esá contida no estoque
            if produto["id"]==id_remover:#Variável que vai identificar se o id_remover está de fato no banco de dados
                produto_encontrado=True
                os.system("cls")
                print(f"\nPRODUTO ENCONTRADO!: \n\nID:{produto['id']}\nNome:{produto['nome']}\nCategoria:{produto['categoria']}\nQuantidade:{produto['quantidade']}\nPreço:{produto['preço']}")#Print do produto para o cliente saber oque ele está descadastrando
                sn=questionary.select(#Questionário
                    "O senhor deseja remover esse produto ?",
                    choices=[
                        "[]Sim",
                        "[]Não"
                    ]
                ).ask()
                if sn=="[]Não":
                    os.system("cls")
                    print("Operação cancelada")
                    input("Aperte enter para continuar")
                    os.system("cls")
                    break
                sn=questionary.select(#Questionário
                    "O senhor tem certeza que deseja descadastrar o produto acima ?",
                    choices=[
                        "[]Sim",
                        "[]Não"
                    ]
                ).ask()
                if sn=="[]Não":
                    os.system("cls")
                    print("Operação cancelada")
                    input("Aperte enter para continuar")
                    os.system("cls")
                    break
                os.system("cls")
                estoque.remove(produto)
                with open("Estoque.txt", "w", encoding="utf-8") as produtos:
                    for produto in estoque:
                        produtos.write(
                        f"{produto['id']},{produto['nome']},{produto['categoria']},{produto['quantidade']},{produto['preço']}\n"
                    )
                    print("Produto removido com sucesso")
                    input("Aperte enter para continuar")
                    os.system("cls")
                    break
        if not produto_encontrado:
            os.system("cls")
            print("O produto não foi encontrado")
            input("Aperte enter para continuar")
            sn=questionary.select(#Questionário
                "O senhor deseja fazer mais algum processo ou prefere encerrar o programa por aqui ?",
                choices=[
                    "[]Fazer outro processo",
                    "[]Encerrar o programa"
                ]
            ).ask()
            if sn=="[]Fazer outro processo":
                os.system("cls")
                continue
            else:
                os.system("cls")
                break
    elif opt=="[]Checar estoque":
        os.system("cls")
        if len(estoque)==0:
            print("Estoque vazio")
            input("aperte enter para continuar")
        else:
            tabela=tabulate(#Estrutura para fazer uma tabela no python usando a biblioteca tabulate
                estoque,
                headers="keys",
                tablefmt="fancy_grid"
            )
            print(tabela)
            sn=questionary.select(#Questionário
               "O senhor deseja importar esta tabela para o excel ? ",
               choices=[
                   "[]Sim",
                   "[]Não"
               ] 
            ).ask()
            if sn=="[]Não":
                input("aperte enter para continuar")
                os.system("cls")
            else:
                df=pd.DataFrame(estoque)#Estrutura para fazer um excel com os dados
                df.to_excel(
                    "Estoque.xlsx",
                    index=False
                )
                print("Planilha criada com sucesso")
                input("Aperte enter para continuar")
                os.system("cls")
    else:
        os.system("cls")
        id_alterar=str(input("Insira o ID do produto que deseja alterar: "))#Entrada do Id para a procura
        produto_encontrado=False #Variável de controle 
        for produto in estoque: 
            if produto["id"]==id_alterar: #If para encontrar o ID pesquisado
                produto_encontrado=True
                print(f"\nPRODUTO ENCONTRADO!: \n\nID:{produto['id']}\nNome:{produto['nome']}\nCategoria:{produto['categoria']}\nQuantidade:{produto['quantidade']}\nPreço:{produto['preço']}")
                sn=questionary.select(#Questionário
                    "O senhor deseja alterar esse produto ?",
                    choices=[
                        "[]Sim",
                        "[]Não"
                    ]
                ).ask()
                if sn=="[]Não":
                    os.system("cls")
                    print("Operação cancelada")
                    input("Aperte enter para continuar")
                    os.system("cls")
                    break
                while True:
                    novo_id=str(input("Insira o novo ID do produto: "))
                    if novo_id==produto["id"]:
                        break
                    if any(p["id"]==novo_id for p in estoque): #Estrutura para não ter repetição de IDs
                        print("Esse ID já está em uso.")
                        input("Aperte enter para tentar novamente")
                        os.system("cls")
                    else:
                        break
                nome=str(input("Insira o novo nome do produto: "))
                cate=str(input("Insira a nova categoria do produto: "))
                try:
                    quant=int(input("Insira a nova quantidade do produto: "))
                    pre=float(input("Insira o novo preço do produto: "))
                except ValueError:
                    print("Valor inválido")
                    input("Aperte enter para continuar")
                    os.system("cls")
                    break
                if quant<0 or pre<0:
                    print("Quantidade ou preço inválidos")
                    input("Aperte enter para continuar")
                    os.system("cls")
                    break
                produto["id"]=novo_id
                produto["nome"]=nome
                produto["categoria"]=cate
                produto["quantidade"]=quant
                produto["preço"]=pre
                with open("Estoque.txt","w",encoding="utf-8") as produtos:
                    for produto in estoque:

                        produtos.write(
                            f"{produto['id']},{produto['nome']},{produto['categoria']},{produto['quantidade']},{produto['preço']}\n"
                        )
                os.system("cls")
                print("Produto alterado com sucesso")
                input("Aperte enter para continuar")
                os.system("cls")
                break
        if not produto_encontrado:#If para caso o python não ache o produto
            print("O produto não foi encontrado")
            input("Aperte enter para continuar")
            os.system("cls")
#FIM DO PROGRAMA
print(lin_tit)
print(r'''░██████████░██████░███     ░███ 
░██          ░██  ░████   ░████ 
░██          ░██  ░██░██ ░██░██ 
░█████████   ░██  ░██ ░████ ░██ 
░██          ░██  ░██  ░██  ░██ 
░██          ░██  ░██       ░██ 
░██        ░██████░██       ░██ 
                                
                                
                                ''')
print(lin_tit)
input("Aperte enter para fechar o programa")