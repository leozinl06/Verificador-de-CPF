def calcula_digito(digitos, peso):
    soma = 0
    for i in range(len(digitos)):
        soma += digitos[i] * peso
        peso -= 1
    digito = (soma * 10) % 11
    return 0 if digito == 10 else digito

cpf = input('Digite o cpf: ')
cpf = cpf.replace('.', '').replace('-', '')

if not (cpf.isdigit() and len(cpf) == 11):
    print("CPF Inválido")
    exit(0)

digitos = [int(d) for d in cpf]

primeiro_digito = calcula_digito(digitos[:9], 10)
segundo_digito = calcula_digito(digitos[:10], 11)

if primeiro_digito == digitos[9] and segundo_digito == digitos[10]:
    print('CPF Válido')
else:
    print('CPF Inválido')