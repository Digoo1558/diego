nome = input ("coloque seu nome")
senha = input ("coloque sua senha")
dominio = input ("coloque seu domínio")
print('Olá:', nome)
print('sua senha é: ', senha)
print('seu domínio é' ,dominio)

email= nome + '@' +dominio
print( 'seu e-mail é:', email)

palavra = 'jaca'
#colocar a string toda maiuscula
print ('colocando o texto em maiusculo', palavra.upper())

PALAVRA = 'JACA'
#colocar string coo toda minucula
print ('colocar o texto em minuscula:' , PALAVRA.lower())


#contar caracter da string
palavra_contar = 'morango'
print ('contar a letra m' , palavra_contar.count ('m'))
print ('contar a letra o' , palavra_contar.count ('o'))
print ('contar a letra r' , palavra_contar.count ('r'))
print ('contar a letra a' , palavra_contar.count ('a'))
print ('contar a letra n' , palavra_contar.count ('n'))
print ('contar a letra g' , palavra_contar.count ('g'))

x = palavra_contar.count('x')
print ('a letra x foi contada', x)

print(email)
a_c = email.count('a')
e_c = email.count('e')
i_c = email.count('i')
o_c = email.count('o')
u_c = email.count('u')
nova_senha = 'a' + str(a_c) + 'e' + str(e_c) + 'i' + str(i_c) + 'o' + str(o_c) + 'u' + str(u_c)
print(nova_senha)
