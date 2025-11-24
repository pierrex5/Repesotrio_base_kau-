import cv2
import numpy as np
import datetime
import os

# URL da câmera do celular
url = "http://172.25.252.247:4747/video"  # Substitua pelo IP do seu celular

# Criar pasta para salvar screenshots
if not os.path.exists("screenshots"):
    os.makedirs("screenshots")

# Carregar classificadores para detecção
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')

# Criar objeto de captura de vídeo
cap = cv2.VideoCapture(url)

# Variável para controlar tempo entre screenshots
ultimo_sorriso = 0
delay_sorriso = 3  # segundos entre screenshots
contador_fotos = 0

print("Iniciando detecção de sorrisos...")
print("Sorria para tirar fotos automaticamente!")
print("Pressione 'q' para sair")

while True:
    # Ler frame da câmera
    ret, frame = cap.read()
    
    if not ret:
        print("Erro ao acessar a câmera")
        break
    
    # Redimensionar frame
    frame = cv2.resize(frame, (640, 480))
    
    # Espelhar o frame (fica mais natural)
    frame = cv2.flip(frame, 1)
    
    # Converter para escala de cinza para detecção
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Detectar faces
    faces = face_cascade.detectMultiScale(
        gray, 
        scaleFactor=1.1, 
        minNeighbors=5, 
        minSize=(30, 30)
    )
    
    sorriso_detectado = False
    
    for (x, y, w, h) in faces:
        # Desenhar retângulo ao redor do rosto
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        cv2.putText(frame, "ROSTO", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
        
        # Região de interesse para o sorriso (parte inferior do rosto)
        roi_gray = gray[y + h//2:y + h, x:x + w]
        roi_color = frame[y + h//2:y + h, x:x + w]
        
        # Detectar sorrisos na região do rosto
        smiles = smile_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.7,
            minNeighbors=20,
            minSize=(25, 15)
        )
        
        for (sx, sy, sw, sh) in smiles:
            # Desenhar retângulo ao redor do sorriso
            cv2.rectangle(roi_color, (sx, sy), (sx + sw, sy + sh), (0, 255, 0), 2)
            cv2.putText(frame, "SORRISO!", (x, y + h + 25), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            sorriso_detectado = True
    
    # Tirar screenshot se sorriso for detectado
    tempo_atual = cv2.getTickCount() / cv2.getTickFrequency()
    
    if sorriso_detectado:
        # Verificar se passou tempo suficiente desde o último sorriso
        if tempo_atual - ultimo_sorriso > delay_sorriso:
            # Gerar nome do arquivo com timestamp
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            nome_arquivo = f"screenshots/sorriso_{timestamp}.jpg"
            
            # Salvar screenshot
            cv2.imwrite(nome_arquivo, frame)
            contador_fotos += 1
            
            print(f"📸 Foto {contador_fotos} salva: {nome_arquivo}")
            
            # Feedback visual
            cv2.putText(frame, "FOTO TIRADA!", (50, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
            
            # Atualizar tempo do último sorriso
            ultimo_sorriso = tempo_atual
    
    # Adicionar informações na tela
    info_texto = f"Fotos tiradas: {contador_fotos} | Rosto detectado: {len(faces)}"
    cv2.putText(frame, info_texto, (10, frame.shape[0] - 10), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
    
    # Instruções na tela
    cv2.putText(frame, "SORRIA PARA TIRAR FOTO!", (10, 30), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    
    # Mostrar frame
    cv2.imshow('Camera do Celular - Detector de Sorrisos', frame)
    
    # Sair com 'q' ou ESC
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q') or key == 27:
        break

# Liberar recursos
cap.release()
cv2.destroyAllWindows()
print(f"Programa finalizado! Total de fotos tiradas: {contador_fotos}")