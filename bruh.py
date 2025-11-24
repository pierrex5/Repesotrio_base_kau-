
import cv2 as comand_vermelho

url_cam = "http://172.25.252.247:4747/video"  # URL do stream de vídeo do celular

def acessar_camera_celular(url):
    # Tenta abrir a câmera pela URL fornecida
    cap = comand_vermelho.VideoCapture(url)
    
    # Verifica se a conexão com o stream foi bem-sucedida
    if not cap.isOpened():
        print("Erro! Não foi possível abrir o stream de vídeo na URL fornecida.")
        print("Verifique se o celular e o PC estão na mesma rede e se a URL está correta.")
        return

    print("Conexão com a câmera estabelecida. Pressione 'Q' para sair.")

    # Obtendo informações sobre a largura, altura e fps do stream
    frame_width = int(cap.get(comand_vermelho.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(comand_vermelho.CAP_PROP_FRAME_HEIGHT))
    fps = 20.0  # Defina a taxa de quadros (ajuste conforme necessário)

    # Tenta usar um codec mais comum para garantir a compatibilidade
    fourcc = comand_vermelho.VideoWriter_fourcc(*'XVID')  # Usando 'XVID' como codec
    out = comand_vermelho.VideoWriter('video_gravado.avi', fourcc, fps, (frame_width, frame_height))

    while True:
        # Captura um quadro do stream
        ret, frame = cap.read()
        
        # Verifica se a captura foi bem-sucedida
        if not ret:
            print("Erro ao capturar quadro. Verifique a conexão de rede ou o stream.")
            break

        # Exibe o quadro na tela
        comand_vermelho.imshow('Camera do Celular (cv2)', frame)

        # Grava o quadro no arquivo de vídeo
        out.write(frame)

        # Interrompe o loop se a tecla 'Q' for pressionada
        if comand_vermelho.waitKey(1) & 0xFF == ord('q'):
            break

    # Libera os recursos e fecha as janelas
    cap.release()
    out.release()
    comand_vermelho.destroyAllWindows()
    print("Gravação concluída e janela fechada.")

# Chama a função para acessar a câmera
acessar_camera_celular(url_cam)
