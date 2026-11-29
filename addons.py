import bcrypt 

def VerficaCpf(cpf):
    todos_iguais = len(set(cpf)) == 1
    if todos_iguais is True:
        return False

    tamanho = len(cpf)
    if tamanho != 11:
        return False

    #verf do 1° digito:
    total = 0
    mul = 10
    for i in range(9):
        valor = int(cpf[i])
        total += valor * mul
        mul -= 1

    resto1 = (total*10)%11
    pdig = int(cpf[9])
    if resto1 == pdig:
        resto1 = True

    #verf do 2° digito:
    total = 0
    mul = 11
    for j in range(10):
        valor = int(cpf[j])
        total += valor * mul
        mul -= 1

    resto2 = (total*10)%11
    if resto2 == 10:
        resto2 = 0
    sdig = int(cpf[10])
    if resto2 == sdig:
        resto2 = True
    else:
        resto2 == False
        
    if resto1 is True and resto2 is True:
        print("foi")
        return True
    else:
        print("não")
        return False


def Cripto(senha):
    byteSenha = senha.encode('utf-8')
    salt = bcrypt.gensalt()
    senhash = bcrypt.hashpw(byteSenha, salt)
    return senhash

def DesCripto(digitado, verdade):
    byteSenha = digitado.encode('utf-8')
    verdade = verdade.encode('utf-8')
    if bcrypt.checkpw(byteSenha, verdade):
        return True
    else:
        return False

