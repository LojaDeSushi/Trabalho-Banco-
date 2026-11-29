import usuario, adm, cadastro

#----------------------Funções usuarios------------------------------
def AddUsuGrupo(NomePerfil):
    print("\n--- Adicionar pessoa em grupo? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("\nNome do Grupo: ")
        usuario.MembrosGrupos(NomePerfil, NomeGrupo)
        Quantidade = int(input("Quantas pessoas add: "))
        for i in range(Quantidade):
            NomeAdd = input("Nome da pessoa a adicionar: ")
            usuario.AddUsuGrupo(NomeGrupo, NomeAdd, "Participante", NomePerfil)

def AlterarMensagem(NomePerfil):
    print("------Escolheu o id da mensagem para alterar?------\n")
    resp = int(input("[99] para voltar [1] alterar mensagem: "))
    if resp == 99:
        return

    else:
        id_mensagem = int(input("Coloque o ID da mensagem: "))
        msg = usuario.SeeMensagemSelect(NomePerfil, id_mensagem)
        if msg is not None:
            confirma = int(input("\n[1] alterar essa mensagem [2] voltar: "))
            if confirma == 2:
                return
            else:
                novoConteudo = input("Novo conteudo da mensagem: ")
                return usuario.AlterMensagem(NomePerfil, novoConteudo, id_mensagem)

        else:
            print("Apenas quem mandou pode editar a mensagem\n")
            return

def Cadastro():
    Nome = input("Seu nome: ")
    Sobrenome = input("Seu sobrenome: ")
    NomePerfil = input("Seu nome de Perfil: ")
    Cpf = input("Seu cpf: ")
    Senha = input("Sua senha: ")

    return cadastro.AddUsuario(NomePerfil, Nome, Sobrenome, Cpf, Senha)

def CriaGrupo(NomePerfil):
    print("--- Criar grupo? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do grupo: ")
        usuario.CriaGrupos(NomeGrupo, NomePerfil)

def DeletaGrupo(NomePerfil):
    print("-------Deletar um Grupo?--------")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do grupo: ")
        usuario.DeletaGrupo(NomePerfil, NomeGrupo)

def DeletarMensagem(NomePerfil):
    print("------Escolheu o id da mensagem para deletar?------\n")
    resp = int(input("[99] para voltar [1] apagar mensagem: "))
    if resp == 99:
        return

    else:
        id_mensagem = int(input("Coloque o ID da mensagem: "))
        msg = usuario.SeeMensagemSelect(NomePerfil, id_mensagem)
        if msg is not None:
            confirma = int(input("[1] apagar essa mensagem [2] voltar: "))
            if confirma == 2:
                return
            else:
                return usuario.DeletaMensagem(NomePerfil, id_mensagem)

        else:
            print("Mensagem inexistente\n")
            return

def Denuncias(NomePerfil):
    print("--- Denunciar? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        print("[1] - Denunciar pessoa\n[2] - Denunciar grupo\n")
        tipo = 0
        while tipo < 1 or tipo > 2:
            tipo = int(input("Sua escolha: "))

        if tipo == 1:
            denunciado = input("Nome de perfil do denunciado: ")
            print("Motivos: [1]")
            motivos = int(input("Motivo da denuncia: [1]- Ofensas\n[2] - Crime de ódio\n[3] - Golpe\n[4] - Falsidade ideológica\n[5] - Ameaças\n[6] - Outros\n"))
            if motivos > 6 or motivos < 1:
                print("Valor invalido\n")
                return
            motivacao = ['Ofensas', 'Crimes de ódio', 'Golpe', 'Falsidade ideológica','Ameaças','outros']
            motivo = motivacao[motivos - 1]
            return usuario.DenunciaUsu(NomePerfil, denunciado, motivo)

        if tipo == 2:
            GrDenunciado = input("Nome do Grupo denunciado: ")
            motivo = input("Motivo da denuncia: ")
            return usuario.DenunciaGrupo(NomePerfil, GrDenunciado, motivo)

def FazerAmizade(NomePerfil):
    print("\n--- Aceitar pedido de amizade? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        amigo = input("Nome de perfil do amigo: ")
        usuario.FazerAmizade(NomePerfil, amigo)

def ListaAmigos(NomePerfil):
    usuario.ListaAmigos(NomePerfil)

def ListaGrupos(NomePerfil):
    lista = usuario.ListaGrupos(NomePerfil)
    print("\nLista de Grupos\n")
    for grupo in lista:
        nome = usuario.BuscaNomeGrupo(grupo[0], NomePerfil)
        print(f"- {nome}")

def loginUsu():
    NomePerfil = input("Seu Nome de Perfil: ")
    Senha = input("Sua senha: ")

    return cadastro.LoginUsu(NomePerfil, Senha)

def loginAdm():
    Nome = input("Seu Nome: ")
    Senha = input("Sua senha: ")

    return cadastro.LoginAdm(Nome, Senha)
      
def MandarPedidoAmigos(NomePerfil):
    print("\n--- Mandar pedido de amizade? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        Amigo = input("Nome de perfil do amigo: ")

    usuario.PedidoAmizade(NomePerfil, Amigo)

def NovasMsgPriv(NomePerfil):
    usuario.VerNewMensagensPriv(NomePerfil)

def NovasMsgGr(NomePerfil):
    usuario.VerNewMensagensGrupo(NomePerfil)

def ParticipantesGrupo(NomePerfil):
    print("\n---------Participantes de grupo----------\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do Grupo: ")
        return usuario.MembrosGrupos(NomePerfil, NomeGrupo)

def RemoverUsuGrupo(NomePerfil):
    print("\n-----------Remover pessoa de grupo? ---------\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do Grupo: ")
        usuario.MembrosGrupos(NomePerfil, NomeGrupo)
        UsuRemover = input("Nome da pessoa: ")
        confirma = int(input("[1] remover essa pessoa [2] voltar: "))
        if confirma == 2:
            return
        else:
            return usuario.RemoveUsuGrupo(NomeGrupo, NomePerfil, UsuRemover)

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
            usuario.SendMensagemPriv(NomePerfil, destinatario, Conteudo)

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
            usuario.SendMensagemGr(NomePerfil, destinatario, Conteudo)

def SeeMensagensPriv(NomePerfil):
    NomeAmigo = input("Nome do amigo: ")
    usuario.VerMensagensPriv(NomePerfil, NomeAmigo)

def SeeMensagensGr(NomePerfil):
    NomeGrupo = input("Nome do Grupo: ")
    usuario.VerMensagensGr(NomeGrupo, NomePerfil)

def VerListaPedidos(NomePerfil):
    print("\n--- Pedidos de amizade! ---\n")
    usuario.ListaPedidosAmizade(NomePerfil)

#----------------------Funções Admin----------------------
