#funcao recebendo e retornando parametro
def nomeDaFuncao(parametro):
    print('Esta funcao recebeu', parametro, ' como parametro.')
    print('O tipo deste parametro , é: ', type(parametro))
    return "\nCurso de Python é top!"

#codigo principal
valor = 10.5
print(nomeDaFuncao(valor))