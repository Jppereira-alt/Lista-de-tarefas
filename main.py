import os
import json

ARQUIVO_DADOS = "dados_listas.json"

carros = []
casas = []
cores = []


def carregar_dados():
    global carros, casas, cores
    if os.path.exists(ARQUIVO_DADOS):
        try:
            with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
                dados = json.load(f)
                carros = dados.get("carros", [])
                casas = dados.get("casas", [])
                cores = dados.get("cores", [])
        except Exception:
            carros, casas, cores = [], [], []

def salvar_dados():
    dados = {
        "carros": carros,
        "casas": casas,
        "cores": cores
    }
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)

def limpar():
    input('aperte qualquer tecla para voltar ao menu: \n')
    os.system('cls')
    main()

def limpar_somente():
    os.system('cls')
def nome_do_programa():
    os.system('cls')
    
    print("""
Você está na área das listas:""")
def tabela():
    print(""" 
              [1].Listar
              [2].Remover
              [3].ver listas
            """)
    resposta_tabela = int(input("Digite qual opção deseja: \n"))

    opcoes(resposta_tabela)



def area_listagem ():
    os.system('cls')
    print("""
 area de listagem de produtos:
            
    Qual deseja listar?
--------------------------          
|        [1]Carro        |
|        [2]Casa         |
|        [3]Cores        |
--------------------------""")
    
def opcoes_lista():
    resposta_da_lista = int(input("\nDigite a opção que deseja: \n"))
    
    if resposta_da_lista == 1:
        os.system('cls')
        print('\n Qual carro voce deseja adicionar?')
        resposta_carro = str(input('adicione: \n'))
        carros.append(resposta_carro)
        salvar_dados()
        print('Carro adicionado com sucesso')
        limpar()
       
        
    elif resposta_da_lista == 2:
        os.system('cls')
        print('\n Qual casa voce deseja adicionar?')
        resposta_casa = str(input('adicione: \n'))
        casas.append(resposta_casa)
        salvar_dados()
        print('casa adicionado com sucesso')
        limpar()
      
        
    elif resposta_da_lista == 3:
        os.system('cls')
        print('\n Quais cores voce deseja adicionar?')
        resposta_cores = str(input('adicione: \n'))
        cores.append(resposta_cores)
        salvar_dados()
        print('cores adicionado com sucesso')
        limpar()
        
    else:
        print('Opção Inexistente')
        limpar()
        
def area_remover_listagem():
    os.system('cls')
    print("""area de remoção de produtos:
            
   Qual deseja Remover?
--------------------------          
|        [1]Carro        |
|        [2]Casa         |
|        [3]Cores        |
--------------------------""")
    
def opcoes_remover():       
    resposta_remover = int(input('Digite a opção que deseja: \n'))
    
    if resposta_remover == 1:
        print(carros)
        remover_especifico = str(input('escreva qual carro será removido: \n'))
        if remover_especifico in carros:
            carros.remove(remover_especifico)
            salvar_dados()
            print('carros removidos com sucesso')
        limpar()
      
        
    if resposta_remover == 2:
        print(casas)
        remover_especifico_casa = str(input('escreva qual casa será removido: \n'))
        if remover_especifico_casa in casas:
            casas.remove(remover_especifico_casa)
            salvar_dados()
            print('casa removidos com sucesso')
        limpar()
        
    if resposta_remover == 3:
        print(cores)
        remover_especifico_cores = str(input('escreva qual cor será removido: \n'))
        if remover_especifico_cores in cores:
            cores.remove(remover_especifico_cores)
            salvar_dados()
            print('cores removidos com sucesso')
        limpar()
        
    else:
        print('Opção Inexistente')
        limpar()
        
def ver_listagem():
    limpar_somente()
    print("""
  Lista de cada opção:
--------------------------          
|        [1]Carro        |
|        [2]Casa         |
|        [3]Cores        |
--------------------------
""")
    
    ver_listas = int(input('Digite a opção que voce deseja: \n'))
    if ver_listas == 1:
        print('Lista atualizada de carros\n')
        print('essa é a listagem \n', carros)
        limpar()
    elif ver_listas == 2:
        print('Lista atualizada de casasN')
        print('essa é a listagem \n', casas)
        limpar()
    elif ver_listas == 3:
        print('Lista atualizada de cores\n')
        print('essa é a listagem \n', cores)
        limpar()
        
    

def opcoes(resposta_tabela):
    if resposta_tabela == 1:
        area_listagem()
        opcoes_lista()
    elif resposta_tabela == 2:
        area_remover_listagem()
        opcoes_remover()
    elif resposta_tabela == 3:
        ver_listagem()

    else:
        print('Opção Inexistente')
        limpar()
        
def main():
    nome_do_programa()
    tabela()
    
if __name__ == "__main__":
    carregar_dados()
    main()