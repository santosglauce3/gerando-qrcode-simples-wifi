import qrcode
#=======aqui eu posso mudar o nome se eu quiser=====
nome_wifi= "RededaGlau"
senha_wifi= "descomplica#10"
segurança= "WPA" #WPA é padrão"
#===================================================
#Aqui eu vou montar um texto que o celular vai entender
wifi_data= f"WIFI:T:{segurança};S:{nome_wifi};P:{senha_wifi};;"

#criando um objeto QR personalizado
qr= qrcode.QRCode(
    version= 1,
    box_size=10,
    border=4,

)

#aqui eu adiciono os dados
qr.add_data(wifi_data)
qr.make(fit=True)

#=========o melhor de todos CORES QR CODE============
fill_color="hotpink"
back_color="white"

#gera o qr code e salva como png
img= qr.make_image (fill_color="hotpink", back_color="white")

img.save("C:\\Users\\Glauciene Santos\\OneDrive\\Área de Trabalho\\wifi_qrcode.png")
 
print("Oba! arquivo criado: wifi_qrcode.png")
