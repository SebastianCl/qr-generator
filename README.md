# QR Generator

Un generador simple de códigos QR en Python que crea imágenes QR personalizables.

## Descripción

Este proyecto permite generar códigos QR a partir de texto o URLs. El código QR generado incluye corrección de errores de alta calidad y se guarda como una imagen PNG.

## Características

- Generación de códigos QR a partir de texto o URLs
- Corrección de errores de alta calidad (ERROR_CORRECT_H)
- Imagen de salida personalizable (colores, tamaño, borde)
- Formato de salida PNG

## Requisitos

- Python 3.7 o superior
- Dependencias listadas en `requirements.txt`

## Instalación

1. Clona este repositorio:
```bash
git clone https://github.com/SebastianCl/qr-generator.git
cd qr-generator
```

2. Crea un entorno virtual (recomendado):
```bash
python -m venv venv
```

3. Activa el entorno virtual:
```bash
# En Windows
venv\Scripts\activate

# En macOS/Linux
source venv/bin/activate
```

4. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

1. Edita el archivo `index.py` para cambiar el contenido del QR:
```python
data = "https://jhonbon.com"  # Cambia esto por tu contenido
```

2. Ejecuta el script:
```bash
python index.py
```

3. El código QR se guardará como `qr_eterno.png` en el directorio actual.

## Personalización

Puedes personalizar varios aspectos del código QR modificando los parámetros en `index.py`:

- **version**: Controla el tamaño del QR (1-40)
- **error_correction**: Nivel de corrección de errores
- **box_size**: Tamaño de cada "caja" del QR
- **border**: Tamaño del borde alrededor del QR
- **fill_color**: Color del código QR
- **back_color**: Color de fondo

## Estructura del proyecto

```
qr-generator/
├── index.py           # Script principal
├── requirements.txt   # Dependencias del proyecto
├── README.md         # Este archivo
└── qr_eterno.png     # Imagen QR generada (se crea al ejecutar)
```

## Dependencias

- `qrcode==8.2`: Librería para generar códigos QR
- `pillow==11.3.0`: Librería para manipulación de imágenes

## Licencia

Este proyecto está bajo la Licencia MIT.

## Autor

SebastianCl
