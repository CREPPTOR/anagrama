# Juego de Anagramas

Aplicacion web basada en Flask donde el jugador debe ordenar las letras de un anagrama para descubrir la palabra correcta.

## Funcionalidades

- Juego de ocho palabras aleatorias.
- Anagramas generados automaticamente.
- Sistema de puntuacion de 10 puntos por respuesta correcta.
- Sistema de vidas(3)
- Mensajes de acierto y error.
- Reinicio de la partida.
- Diseno adaptable para escritorio y dispositivos movidos.

## Tecnologias

- Python
- Flask
- HTML
- CSS

## Requisitos

- Python 3.10 o superior
- Flask

Instala Flask con:

```bash
pip install flask
```

## Ejecucion

Desde la carpeta del proyecto:

```bash
python app.py
```

Luego abre en el navegador:

```text
http://127.0.0.1:5000/
```

## Uso

1. Inicia la aplicacion.
2. Observa las letras desordenadas.
3. Escribe la palabra correspondiente.
4. Pulsa **Comprobar respuesta**.
5. Cada acierto suma 10 puntos.
6. Respuesta incorrecta se le removerá una vida
7.  Usa **Reiniciar juego** para comenzar una partida nueva.

## Estructura del proyecto

```text
anagrama/
├── app.py
├── index.html
├── style.css
├── README.md
└── .gitignore
```
