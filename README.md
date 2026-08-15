# D Wings & Ribs — Sitio web

Sitio de una sola pagina para D Wings & Ribs, National City, CA.
HTML/CSS/JS puro — sin build, sin dependencias, sin npm.

## Estructura

```
index.html     <- toda la pagina (HTML + CSS + JS)
img/           <- las 22 fotos
```

## Como editar cosas comunes

**Horario** — en `index.html`, busca `const SCHEDULE`.
Formato: `dia: [horaAbre, minAbre, horaCierra, minCierra]` en 24 horas.
Ejemplo, cerrar los domingos:
```js
0: 0,              // Sunday cerrado
1: [11, 0, 21, 0], // Monday 11am-9pm
```
Tambien cambia el texto en la tabla `<div class="hours-row" data-day="0">`.

**Telefono** — busca `6195466789` (aparece en varios lugares).

**Direccion** — busca `36 N Euclid`.

**Fotos** — reemplaza el archivo dentro de `img/` con el mismo nombre.
Antes de subirla, comprimela en https://squoosh.app (que no pase de 200 KB).

**Link de ordenar en linea** — busca `order.spoton.com`.

## IMPORTANTE al publicar

Cuando tengas el dominio real, busca `dwingsusa.com` en `index.html`
y reemplazalo por tu dominio en TODAS las lineas donde aparezca
(canonical, og:image, og:url, twitter:image y el bloque de schema).
Son las etiquetas que hacen que salga la foto cuando compartes el
link por WhatsApp o Facebook.

## Deploy

Vercel detecta este repo como sitio estatico automaticamente.
Sin comando de build, sin carpeta de salida — solo conectar y listo.
Cada `git push` republica el sitio solo.
