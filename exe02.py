def soma_imposto(taxa_imposto, custo):
    valor_final = custo * taxa_imposto
    return valor_final

nootebook = 5000
taxa = 1.3

novo_valor =    soma_imposto(taxa_imposto=taxa, custo=nootebook)

print(f"Valor Final: {novo_valor}")
