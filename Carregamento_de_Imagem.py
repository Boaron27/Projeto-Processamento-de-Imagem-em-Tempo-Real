import cv2 #import da biblioteca OpenCV

#Imagem a ser buscada
imagem = cv2.imread('C:/Users/gabri/Desktop/ProjetoProcessamentoDeImagem/Images/people1.jpg')
if imagem is None:
    raise SystemExit(f"Erro: não foi possível carregar a imagem em: {path}")


#Redução de pixels da imagem.
imageReduc = cv2.resize(imagem,(800,600))

#Transformar a imagem na escala de cinza
imageGrayStyle = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

# Mostra (altura, largura, canais)
print("Shape:", imagem.shape , "-Imagem padrão")
print("Shape:", imageReduc.shape , "-Imagem reduzida")
print("Shape:", imageGrayStyle.shape , "-Escala de cinza")

# Mostra a imagem
#cv2.imshow('MinhaImagem', imagem)
#cv2.imshow('MinhaImagem', imageReduc)
cv2.imshow('MinhaImagem', imageGrayStyle)


cv2.waitKey(0)
cv2.destroyAllWindows()
