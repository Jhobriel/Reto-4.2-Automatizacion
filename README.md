
# Reto 4.2 - QA Automation

## Descripción

Proyecto de automatización de pruebas funcionales desarrollado como parte del Reto 4.2.

El objetivo es validar funcionalidades críticas de una tienda virtual mediante una suite automatizada utilizando Python, Playwright, Pytest y el patrón de diseño Page Object Model (POM).

**Sitio bajo prueba:** https://automationexercise.com/

## Tecnologías utilizadas

- Python 3.13
- Playwright
- Pytest
- Allure Report
- Page Object Model (POM)
- Git y GitHub

## Estructura del proyecto

```text
Reto-4.2-Automatizacion/
│
├── pages/
│   ├── cart_page.py
│   ├── checkout_page.py
│   ├── login_page.py
│   ├── products_page.py
│   └── signup_page.py
│
├── tests/
│   ├── conftest.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   ├── test_login.py
│   ├── test_login_negative.py
│   └── test_signup.py
│
├── .gitignore
├── pytest.ini
└── requirements.txt
```

## Escenarios automatizados

La suite contiene cinco pruebas:

| Prueba | Descripción |
|---|---|
| Registro | Validación del formulario inicial de registro |
| Login exitoso | Autenticación con credenciales válidas |
| Carrito | Agregar dos productos y validar cantidades y total |
| Compra | Completar el proceso de compra y validar confirmación |
| Login negativo | Rechazar credenciales incorrectas |

**Nota sobre el alcance:** el escenario de registro implementado valida el diligenciamiento del formulario inicial; no automatiza todavía la creación completa de la cuenta.

## Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/Jhobriel/Reto-4.2-Automatizacion.git
cd Reto-4.2-Automatizacion
```

### 2. Crear entorno virtual

```bash
python -m venv .venv
```

### 3. Activar entorno virtual

En Git Bash:

```bash
source .venv/Scripts/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Instalar Chromium

```bash
python -m playwright install chromium
```

## Configuración de credenciales

Las pruebas de autenticación positiva y compra utilizan variables de entorno.

En Git Bash:

```bash
export QA_LOGIN_EMAIL="tu_correo_de_prueba"
read -s -p "Ingresa tu contraseña: " QA_LOGIN_PASSWORD
echo
export QA_LOGIN_PASSWORD
```

No se deben almacenar contraseñas reales ni credenciales personales en el repositorio.

## Ejecución de pruebas

### Ejecutar toda la suite

```bash
python -m pytest tests/ -v -s
```

### Ejecutar una prueba específica

```bash
python -m pytest tests/test_login.py -v -s
```

```bash
python -m pytest tests/test_cart.py -v -s
```

```bash
python -m pytest tests/test_checkout.py -v -s
```

```bash
python -m pytest tests/test_login_negative.py -v -s
```

```bash
python -m pytest tests/test_signup.py -v -s
```

## Reportes con Allure

Para generar los resultados:

```bash
python -m pytest tests/ -v --alluredir=allure-results --clean-alluredir
```

Generar el reporte HTML:

```bash
allure generate allure-results --clean -o allure-report
```

Abrir el reporte:

```bash
allure open allure-report
```

Se requiere tener instalado Allure Commandline y Java para generar y visualizar los reportes.

## Evidencias

Los resultados de ejecución se gestionan localmente mediante Allure.

Las carpetas de resultados y reportes generados están excluidas del control de versiones para mantener limpio el repositorio.

## Patrón de diseño

El proyecto implementa Page Object Model (POM), separando:

- **Pages:** localizadores e interacciones con las páginas de la aplicación.
- **Tests:** escenarios, pasos y validaciones.
- **conftest.py:** configuración y ciclo de vida del navegador mediante fixtures de Pytest.

## Autor

Proyecto desarrollado como ejercicio práctico de QA Automation.

**Repositorio:**  
https://github.com/Jhobriel/Reto-4.2-Automatizacion
