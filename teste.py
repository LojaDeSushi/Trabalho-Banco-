import base

def cadastro():
    Nome = input("Seu nome: ")
    Sobrenome = input("Seu sobrenome: ")
    NomePerfil = input("Seu nome de Perfil: ")
    Cpf = input("Seu cpf: ")
    Senha = input("Sua senha: ")

    return base.AddUsuario(NomePerfil, Nome, Sobrenome, Cpf, Senha)

def loginUsu():
    NomePerfil = input("Seu Nome de Perfil: ")
    Senha = input("Sua senha: ")

    return base.loginUsu(NomePerfil, Senha)

def loginAdm():
    Nome = input("Seu Nome: ")
    Senha = input("Sua senha: ")

    return base.loginAdm(Nome, Senha)


def CriaGrupo(NomePerfil):
    print("--- Criar grupo? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do grupo: ")
        base.CriaGrupos(NomeGrupo, NomePerfil)

def AddUsuGrupo(NomePerfil):
    print("\n--- Adicionar pessoa em grupo? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do Grupo: ")
        Quantidade = int(input("Quantas pessoas add: "))
        for i in range(Quantidade):
            NomeAdd = input("Nome da pessoa a adicionar: ")
            base.AddUsuGrupo(NomeGrupo, NomeAdd, "Participante", NomePerfil)

def MandarPedidoAmigos(NomePerfil):
    print("\n--- Mandar pedido de amizade? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        Amigo = input("Nome de perfil do amigo: ")

    base.PedidoAmizade(NomePerfil, Amigo)

def VerListaPedidos(NomePerfil):
    print("\n--- Pedidos de amizade! ---\n")
    base.ListaPedidosAmizade(NomePerfil)

def FazerAmizade(NomePerfil):
    print("\n--- Aceitar pedido de amizade? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        amigo = input("Nome de perfil do amigo: ")
        base.FazerAmizade(NomePerfil, amigo)


def SendMensagemPriv(NomePerfil):
    print("\n--- Enviar mensagem privada? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        Mais = int(input("Mandar para quantas pessoas?: "))
        Conteudo = input("Sua mensagem: ")
        for i in range(Mais):
            destinatario = input("Nome Perfil para enviar: ")
            base.SendMensagemPriv(NomePerfil, destinatario, Conteudo)

def SendMensagemGr(NomePerfil):
    print("\n---Enviar mensagem em grupo? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        Mais = int(input("Mandar para quantos grupos?: "))
        Conteudo = input("Sua mensagem: ")
        for i in range(Mais):
            destinatario = input("Nome do grupo para enviar: ")
            base.SendMensagemGr(NomePerfil, destinatario, Conteudo)

def SeeMensagensPriv(NomePerfil):
    NomeAmigo = input("Nome do amigo: ")
    base.VerMensagensPriv(NomePerfil, NomeAmigo)

def SeeMensagensGr(NomePerfil):
    NomeGrupo = input("Nome do Grupo: ")
    base.VerMensagensGr(NomeGrupo, NomePerfil)

def ListaAmigos(NomePerfil):
    base.ListaAmigos(NomePerfil)

def ListaGrupos(NomePerfil):
    lista = base.ListaGrupos(NomePerfil)
    print("\nLista de Grupos\n")
    for grupo in lista:
        nome = base.BuscaNomeGrupo(grupo[0], NomePerfil)
        print(f"- {nome}")

def NovasMsgPriv(NomePerfil):
    base.VerNewMensagensPriv(NomePerfil)

def NovasMsgGr(NomePerfil):
    base.VerNewMensagensGrupo(NomePerfil)

def Denuncias(NomePerfil):
    print("--- Denunciar? ---\n")
    resp = int(input("[99] para voltar [0] para continuar: "))
    if resp == 99:
        return
    else:
        print("[1] - Denunciar pessoa\n[2] - Denunciar grupo\n")
        resp = 0
        while resp < 1 or resp > 2:
            resp = int(input("Sua escolha: "))

        if resp == 1:
            denunciado = input("Nome de perfil do denunciado: ")
            motivo = input("Motivo da denuncia: ")
            return base.DenunciaUsu(NomePerfil, denunciado, motivo)

        if resp == 2:
            GrDenunciado = input("Nome do Grupo denunciado: ")
            motivo = input("Motivo da denuncia: ")
            return base.DenunciaGrupo(NomePerfil, GrDenunciado, motivo)


