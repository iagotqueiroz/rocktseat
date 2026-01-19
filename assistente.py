print('Olá, eu sou a sua assistente, Pytrina. O que você quer fazer hoje?')

comando = input('Digite um comnado: ')

match comando:
    case 'oi':
        print('Oi, como vai você?')
    case 'tchau':
        print('Tchau, foi bom conversar com você!')
    case 'piada':
        print('Sabe qual é o padroeiro das pessoas que trabalham com TI? O São Login')
    case 'clima':
        print('Tá muuuuuuuuito quente!! Deve ter passado de 40°C!')
    case _:
        print('Desculpe, não entendi')