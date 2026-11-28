while True:
    
    atrasos = int(input('Digite aqui o número de vezes em que o aluno se atrasou: '))

    if atrasos >= 3:
        print ('O aluno deverá ser suspenso')

    elif atrasos == 2:
        print ('Mais uma falta e o aluno será suspenso')

    else:
        print ('O aluno pode entrar')