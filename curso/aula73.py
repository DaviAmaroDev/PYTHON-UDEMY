def saudacao(msg, nome):
    return f'{msg}, {nome}!'

def executar(funcao, texto):
    return funcao(texto)

v = executar(saudacao, "Olá, seja bem-vindo ao curso!", "Alice!")
print(v)
