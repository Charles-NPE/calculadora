# Calculadora Avanzada

Una calculadora web moderna y completa con operaciones matemáticas básicas y avanzadas, construida con FastAPI en el backend y HTML/CSS/JavaScript en el frontend.

## 🚀 Características

### Operaciones Básicas
- **Suma** (+)
- **Resta** (-)
- **Multiplicación** (×)
- **División** (÷)
- **Módulo** (%)

### Operaciones Avanzadas
- **Potencia** (x^y)
- **Raíz cuadrada y n-ésima** (√x)
- **Factorial** (x!)
- **Funciones trigonométricas**:
  - Seno (sin)
  - Coseno (cos)
  - Tangente (tan)
- **Logaritmo** (log) - base 10 por defecto, configurable
- **Valor absoluto** (|x|)
- **Redondeo** con decimales configurables

### Características de la Interfaz
- ✨ **Diseño moderno** con gradientes y efectos visuales
- 📱 **Responsive** - funciona en dispositivos móviles
- ⌨️ **Soporte para teclado** - puedes usar el teclado para operaciones
- 📊 **Historial visual** - muestra la operación en curso
- 🎯 **Interfaz intuitiva** con botones organizados por categorías
- ⚡ **Respuesta instantánea** con validación de errores

## 🛠️ Instalación y Uso

### Prerrequisitos
- Python 3.7+
- pip (gestor de paquetes de Python)

### Instalación

1. **Clona o descarga el proyecto**
   ```bash
   cd calculadora
   ```

2. **Instala las dependencias del backend**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Ejecuta el servidor backend**

   **Opción 1 - Script de inicio (recomendado):**
   ```bash
   python start_server.py
   ```

   **Opción 2 - Comando directo:**
   ```bash
   uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
   ```

   **Opción 3 - Windows (archivo batch):**
   ```bash
   iniciar_calculadora.bat
   ```

   El servidor se ejecutará en `http://127.0.0.1:8000`

4. **Abre el frontend**
   - Abre el archivo `frontend/index.html` en tu navegador
   - O ejecuta un servidor local para el frontend

### Uso

#### Operaciones Básicas
1. Usa los botones numéricos para ingresar números
2. Selecciona la operación (+, -, ×, ÷)
3. Ingresa el segundo número
4. Presiona "=" o Enter para calcular

#### Operaciones Avanzadas
1. Haz clic en cualquier botón de función avanzada
2. Ingresa los valores requeridos
3. Presiona "Calcular"

#### Atajos de Teclado
- **Números**: 0-9
- **Operadores**: +, -, *, /
- **Decimal**: .
- **Calcular**: Enter o =
- **Limpiar todo**: Escape
- **Borrar último dígito**: Backspace

## 📁 Estructura del Proyecto

```
calculadora/
├── backend/
│   ├── main.py          # Servidor FastAPI con todas las operaciones
│   └── requirements.txt # Dependencias de Python
├── frontend/
│   └── index.html       # Interfaz de usuario completa
└── README.md           # Documentación
```

## 🔧 API Endpoints

### Operaciones Básicas
- `GET /sumar?a={a}&b={b}` - Suma dos números
- `GET /restar?a={a}&b={b}` - Resta dos números
- `GET /multiplicar?a={a}&b={b}` - Multiplica dos números
- `GET /dividir?a={a}&b={b}` - Divide dos números

### Operaciones Avanzadas
- `GET /potencia?base={base}&exponente={exponente}` - Calcula potencia
- `GET /raiz?numero={numero}&indice={indice}` - Calcula raíz (índice opcional, por defecto 2)
- `GET /factorial?n={n}` - Calcula factorial
- `GET /seno?angulo={angulo}` - Calcula seno (ángulo en grados)
- `GET /coseno?angulo={angulo}` - Calcula coseno (ángulo en grados)
- `GET /tangente?angulo={angulo}` - Calcula tangente (ángulo en grados)
- `GET /logaritmo?numero={numero}&base={base}` - Calcula logaritmo (base opcional, por defecto 10)
- `GET /modulo?a={a}&b={b}` - Calcula módulo
- `GET /absoluto?numero={numero}` - Calcula valor absoluto
- `GET /redondear?numero={numero}&decimales={decimales}` - Redondea número

## 🎨 Características de Diseño

- **Paleta de colores moderna** con gradientes
- **Efectos de hover** y animaciones suaves
- **Tipografía clara** y legible
- **Layout responsive** que se adapta a diferentes tamaños de pantalla
- **Organización visual** de botones por funcionalidad

## 🛡️ Validaciones y Manejo de Errores

- **División por cero** - Muestra error apropiado
- **Raíz de número negativo** - Valida para raíces pares
- **Logaritmo de números no positivos** - Previene errores matemáticos
- **Factorial de números negativos** - No permitido
- **Números demasiado grandes** - Límites para evitar sobrecarga

## 🚀 Tecnologías Utilizadas

- **Backend**: FastAPI (Python)
- **Frontend**: HTML5, CSS3, JavaScript ES6+
- **Estilos**: CSS Grid, Flexbox, Gradientes
- **Comunicación**: REST API con fetch()

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o pull request para sugerir mejoras o reportar bugs.
