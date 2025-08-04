def dividir_grande_txt_em_4(caminho_original):
    import os

    if not os.path.exists(caminho_original):
        print(f'[❌] Arquivo "{caminho_original}" não encontrado.')
        return

    print('[🟡] Contando linhas do arquivo...')
    total_linhas = 0
    with open(caminho_original, 'r', encoding='utf-8') as f:
        for _ in f:
            total_linhas += 1

    print(f'[📊] Total de linhas: {total_linhas}')
    parte = total_linhas // 4
    arquivos_saida = ['senhas1.txt', 'senhas2.txt', 'senhas3.txt', 'senhas4.txt']
    arquivos = [open(nome, 'w', encoding='utf-8') for nome in arquivos_saida]

    print('[🔧] Iniciando divisão...')
    with open(caminho_original, 'r', encoding='utf-8') as entrada:
        for i, linha in enumerate(entrada):
            index_saida = min(i // parte, 3)  # o último pega o resto
            arquivos[index_saida].write(linha)

            # Mostra progresso a cada 1 milhão de linhas (opcional)
            if (i + 1) % 1_000_000 == 0:
                print(f'  > {i + 1} linhas processadas...')

    for f in arquivos:
        f.close()

    print('[✅] Arquivo dividido com sucesso em:')
    for nome in arquivos_saida:
        print(f'    - {nome}')

# ---- Executa ----
if __name__ == '__main__':
    dividir_grande_txt_em_4('senha.txt')
