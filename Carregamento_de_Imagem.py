import cv2 #import da biblioteca OpenCV

#Imagem a ser buscada
imagem = cv2.imread('C:/Users/gabri/Desktop/ProjetoProcessamentoDeImagem/Images/people1.jpg')
if imagem is None:
    raise SystemExit(f"Erro: não foi possível carregar a imagem em: {path}")
imagem2 = cv2.imread('C:/Users/gabri/Desktop/ProjetoProcessamentoDeImagem/Images/people2.jpg')
if imagem is None:
    raise SystemExit(f"Erro: não foi possível carregar a imagem em: {path}")


#Redução de pixels da imagem.
#imagme = cv2.resize(imagem,(800,600))
#imagem2 = cv2.resize(imagem2,(800,600))


#Transformar a imagem na escala de cinza
imageGrayStyle = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
imageGrayStyle2 = cv2.cvtColor(imagem2, cv2.COLOR_BGR2GRAY)

# Mostra (altura, largura, canais)
#print("Shape:", imagem.shape , "-Imagem padrão")
#print("Shape:", imageReduc.shape , "-Imagem reduzida")
#print("Shape:", imageGrayStyle.shape , "-Escala de cinza")

# Mostra a imagem
#cv2.imshow('MinhaImagem', imagem)
#cv2.imshow('MinhaImagem', imageReduc)
#cv2.imshow('MinhaImagem', imageGrayStyle)

#Detectar Olhos

detector_olhos = cv2.CascadeClassifier('C:/Users/gabri/Desktop/ProjetoProcessamentoDeImagem/Images/Cascades/haarcascade_eye.xml')

#Imagem 1
detector_facial = cv2.CascadeClassifier('C:/Users/gabri/Desktop/ProjetoProcessamentoDeImagem/Images/Cascades/haarcascade_frontalface_default.xml')
deteccoes =  detector_facial.detectMultiScale(imageGrayStyle , scaleFactor=1.3, minSize=(30,30))
for x,y,w,h in deteccoes:
   #print(x,y,w,h)
   cv2.rectangle(imagem,(x,y),(x + w ,y + h),(0,255,0),2)

deteccoes_olhos = detector_olhos.detectMultiScale(imageGrayStyle, scaleFactor=1.09,minNeighbors=10,maxSize=(70,70))
for x,y,w,h in deteccoes_olhos:
   print(x,h)
   cv2.rectangle(imagem,(x,y),(x + w ,y + h),(0,0,255),2)

cv2.imshow("Detecção Facial", imagem)
cv2.waitKey(0)
cv2.destroyAllWindows()

#Imagem2
# detector_facial = cv2.CascadeClassifier('C:/Users/gabri/Desktop/ProjetoProcessamentoDeImagem/Images/Cascades/haarcascade_frontalface_default.xml')
# deteccoes =  detector_facial.detectMultiScale(imageGrayStyle2 , scaleFactor=1.2 , minNeighbors=4 , minSize=(32,32), maxSize=(100,100))
# for x,y,w,h in deteccoes:
#     #print(x,y,w,h)
#     cv2.rectangle(imagem2,(x,y),(x + w ,y + h),(0,255,0),2)
# cv2.imshow("Detecção Facial", imagem2)
# cv2.waitKey(0)
# cv2.destroyAllWindows()