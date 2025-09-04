import qrcode

# Contenido que nunca expira (puede ser texto o una URL fija)
data = "https://jhonbon.com"

# Generar QR
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data(data)
qr.make(fit=True)

# Guardar imagen
img = qr.make_image(fill_color="black", back_color="white")
img.save("qrs/qr_eterno.png")