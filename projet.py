print('Bem-vindo à loja de gelados do Walison Henriques.')
print(20 * '_', 'cardápio', 20 * '_')
print(50 * '_')
print('_______|', 'tamanho', '|', 'cupuaçu (CP)', '|', 'açaí (AC)', '|______')
print('_______|', 'P', '|', 'R$ 09,00', '|', 'R$ 11,00', '|_______')
print('_______|', 'M', '|', 'R$ 14,00', '|', 'R$ 16,00', '|_______')
print('_______|', 'G', '|', 'R$ 18,00', '|', 'R$ 20,00', '|_______')
print(50 * '_')

# Preços por sabor e tamanho
precos = {
    'CP': {'P': 9.00, 'M': 14.00, 'G': 18.00},
    'AC': {'P': 11.00, 'M': 16.00, 'G': 20.00},
}

total = 0  # variável referente à acumulação de valores.

while True:
    # CORREÇÃO 1: aceitar minúsculo e espaços em branco.
    # Antes, "cp" ou " cp " era rejeitado como sabor inválido.
    sabor = input('Qual sabor desejado? (CP, AC): ').strip().upper()
    if sabor != 'CP' and sabor != 'AC':
        print('Sabor inválido, tente novamente.')
        continue

    # CORREÇÃO 2: tamanho inválido não volta para o sabor.
    # Antes, ao errar o tamanho, o programa pedia o sabor de novo.
    # Agora ele repete só a pergunta do tamanho.
    while True:
        tamanho = input('Qual o tamanho desejado? (P, M, G): ').strip().upper()
        if tamanho != 'P' and tamanho != 'M' and tamanho != 'G':
            print('Tamanho inválido, tente novamente.')
        else:
            break

    total += precos[sabor][tamanho]

    # CORREÇÃO 3: resposta inválida repete a pergunta "pedir mais?".
    # Antes, ao digitar algo diferente de "sim"/"não", o programa
    # mostrava a mensagem e voltava para pedir um novo sabor,
    # obrigando o usuário a fazer outro pedido sem querer.
    while True:
        # Aceita "nao" sem acento, "sim"/"não" em minúsculo/maiúsculo.
        continuar = input('Deseja pedir algo mais? (sim/não): ').strip().lower()
        if continuar == 'sim':
            break  # sai do loop de "continuar" e volta a pedir um sabor
        elif continuar == 'não' or continuar == 'nao':
            break
        else:
            print('Escolha sim ou não, tente novamente.')

    if continuar == 'não' or continuar == 'nao':
        break

# CORREÇÃO 4: formatar o total com 2 casas decimais.
# Antes, saía "R$20.0". Agora sai "R$ 20,00".
print(f'O total a ser pago é R$ {total:.2f}'.replace('.', ',') + '.')
