import teste

def MenuLogin():
    print("-------- Menu inicial ---------\n")
    print("[1] - Fazer login\n[2] - Cadastro\n[3] - Adminstração\n")
    resp = 0
    while resp < 1 or resp > 2:
        resp = int(input("Sua escolha: "))

    if resp == 1:
        usuario = teste.loginUsu()
        if usuario is not None:
            MenuOps(usuario)

    if resp == 2:
        usuario = teste.cadastro()
        if usuario is not None:
            MenuOps(usuario)

    if resp == 3:
        usuario = teste.loginAdm()

    return usuario

#------------Menu Cliente------------
def MenuOps(NomePerfil):
    print(f"\n-------- Pagina de {NomePerfil} --------")
    while True:
        print("[1] - Caixa de entrada\n[2] - Ver mensagem\n[3] - Enviar mensagem\n"
        "[4] - Ver pedidos de amizade\n[5] - Mandar pedido de amizade\n[6] - Lista\n[7] - Denunciar\n"
        "[8] - Criar grupo\n[9] - Deletar Grupo\n[10] - Add Pessoa Grupo\n[11] - Remover pessoa grupo\n[12] - Participantes\n"
        "[13] - Deletar mensagem\n[14] - Alterar mensagem\n[99] - Sair")
        resp = int(input("Sua escolha: "))

        if resp == 99:
            print("Byee!")
            break
        
        if resp == 1: #caixa mensagem
            teste.NovasMsgGr(NomePerfil)
            teste.NovasMsgPriv(NomePerfil)

        if resp == 2: #ver mensagens
            tipo = int(input("\n[1] - Grupos\n[2] - Privadas\nQual? "))
            if tipo == 1:
                teste.ListaGrupos(NomePerfil)
                teste.SeeMensagensGr(NomePerfil)
            if tipo == 2:
                teste.ListaAmigos(NomePerfil)
                teste.SeeMensagensPriv(NomePerfil)

        if resp == 3: #enviar mensagem
            tipo = int(input("\nEnviar mensagens!\n[1] - Grupos\n[2] - Privadas\nQual? "))
            if tipo == 1:
                teste.SendMensagemGr(NomePerfil)
            if tipo == 2:
                teste.SendMensagemPriv(NomePerfil)

        if resp == 4: #pedidos de amizade
            lista = teste.VerListaPedidos(NomePerfil)
            if lista is not None:
                teste.FazerAmizade(NomePerfil)

        if resp == 5: #mandar pedidos de amizade
            teste.MandarPedidoAmigos(NomePerfil)

        if resp == 6: #lista de grupos de amigos
            teste.ListaAmigos(NomePerfil)
            teste.ListaGrupos(NomePerfil)

        if resp == 7: #denunciar
            teste.Denuncias(NomePerfil)

        if resp == 8: #Criar e add pessoas
            teste.CriaGrupo(NomePerfil)
            teste.AddUsuGrupo(NomePerfil)

        if resp == 9: #deletar grupo
            teste.DeletaGrupo(NomePerfil)

        if resp == 10: #add pessoas
            teste.AddUsuGrupo(NomePerfil)

        if resp == 11: #remover pessoas
            teste.RemoverUsuGrupo(NomePerfil)

        if resp == 12: #participantes do grupo
            teste.ParticipantesGrupo(NomePerfil)

        if resp == 13: #deletar mensagem
            teste.DeletarMensagem(NomePerfil)

        if resp == 14: #alterar mensagem
            teste.AlterarMensagem(NomePerfil)

        input("\npressione enter para voltar ao menu\n")
    
#------------Menu Admin---------------
def MenuAdm(Nome):
    print(f"\n-------- Pagina de {Nome} --------")
    
def main():
    MenuLogin()

main()