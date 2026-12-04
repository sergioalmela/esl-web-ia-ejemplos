# Taller de terminal Linux · ejemplo web

Ejemplo de ElSoftwareLibre para crear una página estática y publicarla conservando sus archivos. El taller del ejemplo es ficticio.

Para verlo en local, abre `docs/index.html` o sirve la carpeta con Python.

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

La demo se publica desde `main` y la carpeta `/docs` con GitHub Pages. Usa HTML y CSS, sin dependencias, cuentas ni servicios externos.

La carpeta `demo-vite` contiene una variante mínima que compila el JavaScript y CSS en `dist`. Sirve para practicar el despliegue de una web estática con un entorno de compilación parecido al de un proyecto antiguo de Lovable. Usa Node.js y npm.

```bash
cd demo-vite
npm ci
npm run build
npm run preview -- --host 127.0.0.1
```

## Python

- [gastos-csv/](gastos-csv/) suma gastos ficticios por categoría. Incluye la versión que sólo acepta el punto decimal, la corrección y las pruebas.
