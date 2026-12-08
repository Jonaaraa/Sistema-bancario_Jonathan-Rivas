## Flujo bancario del programa

El funcionamiento del sistema comienza con la apertura de una cuenta y continúa con las operaciones bancarias que puede realizar el usuario.

### Secuencia de funcionamiento

1. **Inicio:** se ejecuta el programa y se establece la conexión con SQLite.
2. **Creación de cuenta:** el usuario captura el nombre del titular y el sistema genera un número único.
3. **Registro:** se guarda la cuenta en la base de datos con saldo inicial de $0.00.
4. **Búsqueda:** el sistema localiza la cuenta utilizando su número.
5. **Operación bancaria:** el usuario selecciona depósito o retiro.
6. **Validación:** se comprueba que el importe sea válido y que exista saldo suficiente para realizar un retiro.
7. **Actualización:** se modifica el saldo y se registra el movimiento en la base de datos.
8. **Consulta:** se muestra el saldo actualizado y el historial de operaciones.
9. **Finalización:** al cerrar el programa, la información permanece almacenada en SQLite.

## Explicación de las clases y su colaboración

El programa utiliza POO mediante una clase principal llamada `BancoApp`, que organiza los elementos de la interfaz y las operaciones bancarias.

### Clase BancoApp

Es la clase principal del sistema. Se encarga de crear la ventana, organizar los campos de captura, configurar los botones y ejecutar las funciones bancarias.

Entre sus métodos principales se encuentran:

- `crear_tablas()`: crea las tablas de la base de datos.
- `abrir_cuenta()`: registra una nueva cuenta.
- `buscar_cuenta()`: localiza una cuenta por su número.
- `depositar()`: realiza depósitos.
- `retirar()`: realiza retiros y valida el saldo disponible.
- `mostrar_movimientos()`: consulta y muestra el historial.
- `limpiar()`: restablece los campos.
- `salir()`: cierra el programa.

### Clases y herramientas utilizadas

Además de `BancoApp`, se utilizan clases de las bibliotecas de Python:

- **Tk:** crea la ventana principal de la aplicación.
- **Label:** muestra títulos y etiquetas.
- **Entry:** permite capturar información.
- **Button:** ejecuta las funciones del programa mediante botones.
- **Treeview:** presenta los movimientos bancarios en forma de tabla.
- **Connection y Cursor de SQLite:** permiten conectar con la base de datos y ejecutar consultas.

### ¿Cómo colaboran?

La clase `BancoApp` coordina los elementos de Tkinter y los objetos de SQLite. Cuando el usuario pulsa un botón, se ejecuta el método correspondiente. Este método valida los datos, consulta o modifica la base de datos y después actualiza la información que aparece en la ventana.

De esta manera, la interfaz gráfica permite la interacción con el usuario, mientras que SQLite conserva las cuentas y los movimientos bancarios.

**Conclusión:** La aplicación integra Python, Tkinter y SQLite para administrar cuentas bancarias mediante una interfaz gráfica. La Programación Orientada a Objetos permite organizar las funciones del sistema y facilitar su funcionamiento y mantenimiento.