# Manual de usuario, guía de instalación y funcionamiento del Sistema Bancario

## 1. Manual de usuario

El Sistema Bancario es una aplicación de escritorio desarrollada en Python que permite administrar cuentas bancarias y realizar operaciones básicas mediante una interfaz gráfica.

### Funciones del programa

- **Abrir cuenta:** permite registrar el nombre del titular, generar un número de cuenta único e iniciar con un saldo de $0.00.
- **Buscar cuenta:** permite localizar una cuenta mediante su número.
- **Depositar:** permite agregar dinero a una cuenta y actualizar el saldo disponible.
- **Retirar:** permite retirar dinero, siempre que exista saldo suficiente.
- **Limpiar:** borra los campos de captura y restablece la información mostrada.
- **Salir:** cierra la aplicación y la conexión con la base de datos.

### Uso del sistema

1. Ingresar el nombre completo del titular.
2. Seleccionar el botón **Abrir cuenta**.
3. El sistema genera un número de cuenta y muestra el saldo inicial.
4. Para localizar una cuenta, introducir su número y seleccionar **Buscar**.
5. Ingresar el importe deseado y seleccionar **Depositar** o **Retirar**.
6. Consultar el saldo actualizado y el historial de movimientos.
7. Utilizar **Salir** para cerrar el programa.

## 2. Guía de instalación y ejecución

### Requisitos
- Python instalado.
- PyCharm o Visual Studio Code.
- Bibliotecas Tkinter y SQLite.

### Instalación

1. Instalar o abrir PyCharm o Visual Studio Code.
2. Crear una carpeta llamada `Sistema_Bancario` o ejecutar desde la carpeta ya creada.
3. Guardar el archivo del programa dentro de esa carpeta con el nombre `banco main.py`.
4. Abrir el programa.

### Ejecución

1. Ejecutar programa.
2. Esperar a que aparezca la ventana del Sistema Bancario.
3. La aplicación crea automáticamente el archivo `banco.db` y las tablas necesarias cuando no existen.
4. Comenzar a registrar cuentas y realizar operaciones.

**Importante:** conservar el archivo `banco.db` en la misma carpeta del programa para mantener las cuentas y movimientos guardados. No eliminarlo al cerrar la aplicación.