# Pokédex Global Dashboard

Dashboard interactivo de Streamlit para explorar datos de Pokémon con visualizaciones avanzadas.

## 🚀 Desplegar en Streamlit Community Cloud

### Paso 1: Subir tu código a GitHub

1. **Inicializar Git** (si aún no lo has hecho):
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Pokédex Dashboard"
   ```

2. **Crear un repositorio en GitHub**:
   - Ve a [github.com](https://github.com) y crea un nuevo repositorio
   - **NO** marques "Initialize with README" si ya tienes archivos locales

3. **Conectar y subir tu código**:
   ```bash
   git remote add origin https://github.com/TU_USUARIO/TU_REPOSITORIO.git
   git branch -M main
   git push -u origin main
   ```

### Paso 2: Desplegar en Streamlit Community Cloud

1. **Ir a Streamlit Community Cloud**:
   - Visita: https://share.streamlit.io/
   - Inicia sesión con tu cuenta de GitHub

2. **Conectar tu repositorio**:
   - Haz clic en "New app"
   - Selecciona tu repositorio de la lista
   - Selecciona la rama (normalmente `main` o `master`)
   - Especifica el archivo principal: `app.py`
   - Haz clic en "Deploy!"

3. **Esperar el despliegue**:
   - Streamlit instalará las dependencias de `requirements.txt`
   - Tu app estará disponible en: `https://TU-USUARIO-TU-REPO.streamlit.app`

### ⚙️ Requisitos

- Archivo `app.py` (tu aplicación principal)
- Archivo `requirements.txt` (dependencias)
- Archivo `pokedex_enriquecida.csv` (debe estar en el repositorio)
- Archivo `config.toml` (configuración opcional del tema)

### 📝 Notas Importantes

- **Archivos de datos**: Asegúrate de que `pokedex_enriquecida.csv` esté en el repositorio
- **Archivos grandes**: Si el CSV es muy grande (>100MB), considera usar Git LFS o almacenar en un servicio externo
- **Actualizaciones**: Cada vez que hagas `git push`, Streamlit redeployará automáticamente tu app

### 🔧 Solución de Problemas

Si tienes errores:
1. Revisa los logs en Streamlit Community Cloud
2. Verifica que todas las dependencias estén en `requirements.txt`
3. Asegúrate de que el archivo CSV esté en la ruta correcta
4. Verifica que el archivo principal se llame `app.py` o ajusta la configuración en Streamlit

## 📦 Dependencias

- streamlit
- pandas
- plotly
- numpy

## 🎮 Características

- 7 dashboards interactivos
- Visualizaciones con Plotly
- Filtros avanzados
- Análisis comparativo de Pokémon

