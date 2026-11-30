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
            usuario.AddUsuGrupo(NomeGrupo, NomeAdd, NomePerfil)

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

def AtivaGrupo(NomePerfil):
    print("-------Ativar um Grupo?--------")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do grupo: ")
        usuario.AtivaGrupo(NomeGrupo, NomePerfil)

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

def DesativaGrupo(NomePerfil):
    print("-------Desativar um Grupo?--------")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do grupo: ")
        usuario.DesativaGrupo(NomeGrupo, NomePerfil)

def DesativaPerfil(NomePerfil):
    print("-------Desativar seu perfil?--------")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        usuario.DesativaUsu(NomePerfil)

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
    print("\n-----------Lista de amigos----------")
    usuario.ListaAmigos(NomePerfil)

def ListaGrupos(NomePerfil):
    lista = usuario.ListaGrupos(NomePerfil)
    print("\n-----------Lista de Grupos---------")
    for grupo in lista:
        nome = usuario.BuscaNomeGrupo(grupo[0], NomePerfil)
        print(f"- {nome}")

def loginUsu():
    NomePerfil = input("Seu Nome de Perfil: ")
    Senha = input("Sua senha: ")

    return cadastro.LoginUsu(NomePerfil, Senha)
      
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
def loginAdm():
    Nome = input("Seu Nome: ")
    Senha = input("Sua senha: ")

    return cadastro.LoginAdm(Nome, Senha)

def AddAdm():
    print("\n--- Adicionar administrador? ---\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        Quantidade = int(input("Quantas pessoas add: "))
        for i in range(Quantidade):
            Nome = input("Primeiro nome: ")
            Sobrenome = input("Sobrenome: ")
            NomeAdm = input("Nome de login: ")
            senha = input("Senha: ")
            cpf = input("Seu cpf (só numeros): ")

            adm.AddAdmin(NomeAdm, Nome, Sobrenome, senha, cpf)

def AtivaGrupoAdm():
    print("-------Desativar um Grupo?--------")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do grupo: ")
        adm.AtivaGrupo(NomeGrupo)

def AtivaUsuAdm():
    print("-------Ativar um Usuário?--------")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomePerfil = input("Nome do usuario: ")
        adm.AtivaUsu(NomePerfil)

def DesativaGrupoAdm():
    print("-------Desativar um Grupo?--------")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do grupo: ")
        adm.DesativaGrupo(NomeGrupo)

def DesativaUsuAdm():
    print("-------Desativar um Usuário?--------")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomePerfil = input("Nome do usuario: ")
        adm.DesativaUsu(NomePerfil)

def DeletarGrupoAdm():
    print("-------Deletar um Grupo?--------")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do grupo: ")
        adm.DeletarGrupo(NomeGrupo)

def ListaUsuariosAdm():
    print("\n------------Usuários------------")
    return adm.ListaUsuarios()

def ListaGruposAdm():
    print("\n-------------Grupos-------------")
    return adm.ListaGrupos()

def MembrosGrupoAdm():
    print("\n---------Participantes de grupo----------\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do Grupo: ")
        return adm.MembrosGrupos(NomeGrupo)

def GrDenunciados():
    print("\n-----------Grupos com mais de 3 denuncias-----------")
    adm.GrupoDenuncia()

def PessoasDenunciadas():
    print("\n-----------Pessoas com mais de 3 denuncias-----------")
    adm.PessoasDenuncia()

def PercentualMsg():
    print("\n------------ Porcentagem de mensagens-----------")
    adm.PercentualMsg()

def MaisAmigo():
    print("\n----------- Pessoa com mais amigos -----------")
    adm.MaisAmigos()

def MotivosGrupos():
    print("\n-----------Motivos de denuncia de grupos---------")
    adm.MotivosDenunciaGrupos()

def MotivosPessoas():
    print("\n-----------Motivos de denuncia de pessoas--------")
    adm.MotivosDenunciaPessoas()

def QuantiPessoasGrupo():
    print("\n-----------Quantidade de pessoas nos grupos----------")
    adm.QuantiPessoasGrupo()

def MaisGrupos():
    print("\n-----------Pessoas em mais grupos-------------")
    adm.PessoasMaisGrupos()

def PessoaInativa():
    print("\n------------Pessoa mais inativa------------")
    adm.PessoaInativaMsg()

def TempoMsgPessoa():
    print("\n------------Quantas mensagens recebidas/enviadas em um tempo p/ pessoa---------")
    NomePerfil = input("Nome de perfil da pessoa: ")
    Inicio = input("aaaa-mm-dd de inicio do periodo: ")
    Fim = input("aaaa-mm-dd de final do periodo: ")
    adm.MsgPessoaTempo(NomePerfil, Inicio, Fim)

def RemovePessoaGrupoAdm():
    print("\n-----------Remover pessoa de grupo? ---------\n")
    resp = int(input("[99] para voltar [1] para continuar: "))
    if resp == 99:
        return
    else:
        NomeGrupo = input("Nome do Grupo: ")
        adm.MembrosGrupos(NomeGrupo)
        UsuRemover = input("Nome da pessoa: ")
        confirma = int(input("[1] remover essa pessoa [2] voltar: "))
        if confirma == 2:
            return
        else:
            return adm.RemoveUsuGrupo(NomeGrupo, UsuRemover)

