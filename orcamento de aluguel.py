import csv
print ("--- Orcamento de Aluguel - imobiliaria -R .M---")

print("\nTipos de Imoveis Disponivéis: ")
print("1- apartamentos - (R$ 700,00 / 1 Quarto)")
print("2- casas-(R$ 900,00)/ 1 Quarto)")
print("3- Estudio-(R$ 1200,00)")

#bugsai
while True:
    try:
        tipo = int(input("Digite o tipo desejado (1,2 ou 3:)"))
       
        if tipo in [1 , 2 , 3 ]:
            break # sai se tivercerto
        else:
            print("Opcão invalida! Tente novamnete.\n")
            
    except ValueError:
        print("Erro: Digite apenas numeros !\n")

# selection
if tipo == 1:
    tipo_imovel = "apartamento"
    valor_base = 700
elif tipo == 2 :
    tipo_imovel = "casa"
    valor_base =900
elif tipo == 3:
    tipo_imovel ="estudio"
    valor_base = 1200

if tipo in[ 1 ,2]: #apartamento ou casa
    quartos = int(input("Quantos quartos( 1 ou 2)? "))
    garagem = input (" Deseja vaga de garagem ?( s/n):").lower()     
else:
    quartos = 1 #estudio não tem quartos extras
    garagem = input("Deseja vagas de estacionamneto ?( s/n): ").lower()          

#Cal de acrescimos
#Quartos extras
if tipo == 1 and quartos == 2:
    valor_base += 200
elif tipo == 2 and quartos == 2:
    valor_base += 250

#Garagem / Estacionamento
if tipo in [ 1, 2] and garagem == "s":
    valor_base += 300
elif tipo == 3 and garagem =="s":
    vagas - int(input("Quantas vagas ? ( minimo 2:) "))      
    if vagas >= 2:
        valor_base += 250 + (vagas -2 ) * 60

#desconto
if tipo == 1:
    criancas = input(" Possui Crincas? (s/n): ").lower()
    if criancas == "n":
        desconto = valor_base * 0.05
        valor_base -= desconto
        print(f"desconto aplicado: R$ { desconto:.2f}")        

#calculo do contrato
valor_contrato = 2000
parcelas_contrato = int (input("Em quantas vezes deseja dividir o contrato? (1 a 5): "))
valor_parcela_contrato = valor_contrato  / parcelas_contrato

#resultadofinal
print("\n===orcamento final ===")
print(f"Tipo de imovel: {tipo_imovel}")
print(f"valor mensal do aluguel : R$ { valor_base:.2f}")
print(f"valor do contrato : R$ {valor_contrato :.2f}")
print(f"parcelas do contrato ({parcelas_contrato}x): R$ { valor_parcela_contrato: .2f} cada")

#arquivo csv
parcelas = []
for mes in range( 1,13):
    parcelas.append([f"MÊs {mes}", f"R${valor_base:.2f}"])

with open ("orcamento_aluguel.csv", "w", newline="") as arquivo:
    escritor = csv.writer(arquivo)
    escritor. writerow(["Mês" , "valor"])   
    escritor.writerows(parcelas)

print("orcamento de aluguel import.main.py!")    
   




