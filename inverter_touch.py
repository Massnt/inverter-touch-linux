import subprocess

def encontrar_dispositivo_touch():
    try:
        resultado = subprocess.check_output(['xinput', '--list'], text=True)
        for linha in resultado.split('\n'):
            if 'Touch p303' in linha.lower():
                partes = linha.split('\t')
                for parte in partes:
                    if parte.startswith('id='):
                        return parte.replace('id=', '').strip()
        print("Dispositivo Touch p303 não encontrado.")
        return None
    except subprocess.CalledProcessError as e:
        print("Erro ao executar xinput:", e)
        return None

def aplicar_matriz_transformacao(id_touch):
    matriz = ['0', '-1', '1', '1', '0', '0', '0', '0', '1']
    try:
        subprocess.run(['xinput', 'set-prop', id_touch,
                        '--type=float', 'Coordinate Transformation Matrix'] + matriz,
                       check=True)
        print(f"Matriz aplicada ao dispositivo com ID {id_touch}.")
    except subprocess.CalledProcessError as e:
        print("Erro ao aplicar matriz:", e)

if __name__ == '__main__':
    id_touch = encontrar_dispositivo_touch()
    if id_touch:
        aplicar_matriz_transformacao(id_touch)
