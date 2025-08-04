import multiprocessing
import time

# Função que tenta quebrar a senha usando um arquivo
def testar_senhas(caminho_arquivo, senha_correta, stop_event):
    with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            if stop_event.is_set():
                print(f'[{caminho_arquivo}] Interrompido: outro processo já achou a senha.')
                break

            tentativa = linha.strip()
            print(f'[{caminho_arquivo}] Testando: {tentativa}')
            time.sleep(0.05)  # Simula tempo de processamento

            if tentativa == senha_correta:
                print(f'\n✅ [SUCESSO] Senha encontrada em {caminho_arquivo}: {tentativa}\n')
                stop_event.set()
                break

if __name__ == '__main__':
    senha_alvo = 'test123'  # A senha a ser descoberta

    # Lista de arquivos (você pode criar senhas1.txt até senhas4.txt)
    arquivos = ['senhas1.txt', 'senhas2.txt', 'senhas3.txt', 'senhas4.txt']

    stop_event = multiprocessing.Event()  # Flag compartilhada entre os processos

    processos = []
    for arquivo in arquivos:
        p = multiprocessing.Process(target=testar_senhas, args=(arquivo, senha_alvo, stop_event))
        p.start()
        processos.append(p)

    for p in processos:
        p.join()

    print('[INFO] Todos os processos finalizaram.')
