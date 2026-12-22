# Publicar Escòla (escola.efva.app)

`web/index.html` es la app completa (se regenera sola con `python3 motor/build_app.py`).

## Cloudflare Pages (gratis)
1. Cuenta gratuita en Cloudflare → Workers y Pages → Crear → Pages → Conectar con Git → repositorio `pretzhet-ink`.
2. Comando de compilación: vacío. Directorio de salida: `web`.
3. Pages → Dominios personalizados → añadir `escola.efva.app`.
4. En el DNS de `efva.app`, crear un registro CNAME `escola` → `<proyecto>.pages.dev` (Cloudflare indica el valor exacto).

Cada cambio subido a la rama principal se publica solo en unos minutos.

## Acceso directo y actualizaciones

Edita la interfaz en `motor/app_template.html`. Al compilar, sube juntos
`web/index.html` y `web/version.json`. El generador calcula la versión a partir
del HTML y los datos. La app la comprueba al abrirse, al volver a primer plano,
al recuperar la conexión y cada cinco minutos de uso. Si cambia, pide actualizar
antes de continuar. La primera vez, las pestañas anteriores a esta función
necesitan una recarga manual.

Para comprobar el acceso directo en iPhone, abre la web en Safari, pulsa
Compartir → Añadir a pantalla de inicio y comprueba el icono y el nombre
«Era Escòla». Al abrirla como app web, la guía debe desaparecer.
