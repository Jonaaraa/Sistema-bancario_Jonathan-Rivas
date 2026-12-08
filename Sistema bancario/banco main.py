
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
from decimal import Decimal, InvalidOperation
import secrets


class BancoApp:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Sistema Bancario")
        self.ventana.geometry("950x680")
        self.ventana.config(bg="#DDEBF7")

        # Crear o conectar con la base de datos
        self.conexion = sqlite3.connect("banco.db")
        self.cursor = self.conexion.cursor()

        # Activar relaciones entre tablas
        self.cursor.execute("PRAGMA foreign_keys = ON")

        # Crear tablas
        self.crear_tablas()

        # -----------------------------
        # TÍTULO
        # -----------------------------
        titulo = tk.Label(
            self.ventana,
            text="SISTEMA BANCARIO",
            font=("Arial", 20, "bold"),
            bg="#DDEBF7",
            fg="#1F4E78"
        )
        titulo.pack(pady=15)

        # -----------------------------
        # FRAME DE DATOS
        # -----------------------------
        frame_datos = tk.Frame(
            self.ventana,
            bg="#DDEBF7"
        )
        frame_datos.pack(pady=10)

        # Nombre del titular
        tk.Label(
            frame_datos,
            text="Titular:",
            bg="#DDEBF7",
            font=("Arial", 11)
        ).grid(row=0, column=0, padx=10, pady=8)

        self.txt_titular = tk.Entry(
            frame_datos,
            width=30
        )
        self.txt_titular.grid(row=0, column=1, padx=10)

        # Número de cuenta
        tk.Label(
            frame_datos,
            text="Número de cuenta:",
            bg="#DDEBF7",
            font=("Arial", 11)
        ).grid(row=0, column=2, padx=10, pady=8)

        self.txt_cuenta = tk.Entry(
            frame_datos,
            width=25
        )
        self.txt_cuenta.grid(row=0, column=3, padx=10)

        # Importe
        tk.Label(
            frame_datos,
            text="Importe:",
            bg="#DDEBF7",
            font=("Arial", 11)
        ).grid(row=1, column=0, padx=10, pady=8)

        self.txt_importe = tk.Entry(
            frame_datos,
            width=30
        )
        self.txt_importe.grid(row=1, column=1, padx=10)

        # Saldo
        tk.Label(
            frame_datos,
            text="Saldo disponible:",
            bg="#DDEBF7",
            font=("Arial", 11, "bold")
        ).grid(row=1, column=2, padx=10, pady=8)

        self.lbl_saldo = tk.Label(
            frame_datos,
            text="$0.00",
            bg="#DDEBF7",
            fg="#1F4E78",
            font=("Arial", 12, "bold")
        )
        self.lbl_saldo.grid(row=1, column=3, padx=10)

        # MOSTRAR NOMBRE DEL TITULAR
        self.lbl_titular_cuenta = tk.Label(
            frame_datos,
            text="Titular de la cuenta: --",
            bg="#DDEBF7",
            fg="#1F4E78",
            font=("Arial", 11, "bold")
        )
        self.lbl_titular_cuenta.grid(
            row=2,
            column=0,
            columnspan=4,
            pady=5
        )

        # -----------------------------
        # FRAME DE BOTONES
        # -----------------------------
        frame_botones = tk.Frame(
            self.ventana,
            bg="#DDEBF7"
        )
        frame_botones.pack(pady=15)

        tk.Button(
            frame_botones,
            text="Abrir cuenta",
            width=13,
            bg="#70AD47",
            fg="white",
            command=self.abrir_cuenta
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            frame_botones,
            text="Buscar",
            width=12,
            bg="#ED7D31",
            fg="white",
            command=self.buscar_cuenta
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            frame_botones,
            text="Depositar",
            width=12,
            bg="#5B9BD5",
            fg="white",
            command=self.depositar
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            frame_botones,
            text="Retirar",
            width=12,
            bg="#C00000",
            fg="white",
            command=self.retirar
        ).grid(row=0, column=3, padx=5)

        tk.Button(
            frame_botones,
            text="Limpiar",
            width=12,
            bg="#A5A5A5",
            fg="white",
            command=self.limpiar
        ).grid(row=0, column=4, padx=5)

        tk.Button(
            frame_botones,
            text="Salir",
            width=12,
            bg="#7030A0",
            fg="white",
            command=self.salir
        ).grid(row=0, column=5, padx=5)

        # -----------------------------
        # DATAGRID - TREEVIEW
        # -----------------------------
        frame_tabla = tk.Frame(self.ventana)

        frame_tabla.pack(
            pady=10,
            padx=20,
            fill="both",
            expand=True
        )

        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=(
                "fecha",
                "tipo",
                "importe",
                "saldo"
            ),
            show="headings"
        )

        # Encabezados
        self.tabla.heading("fecha", text="Fecha y hora")
        self.tabla.heading("tipo", text="Operación")
        self.tabla.heading("importe", text="Importe (MXN)")
        self.tabla.heading("saldo", text="Saldo (MXN)")

        # Tamaño de columnas
        self.tabla.column("fecha", width=200)
        self.tabla.column("tipo", width=150)
        self.tabla.column("importe", width=150)
        self.tabla.column("saldo", width=150)

        self.tabla.pack(
            fill="both",
            expand=True
        )

        # Mostrar información al iniciar
        self.mostrar_movimientos()

        self.ventana.protocol(
            "WM_DELETE_WINDOW",
            self.salir
        )

    # =====================================================
    # CREAR TABLAS
    # =====================================================
    def crear_tablas(self):

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS cuentas(
                numero TEXT PRIMARY KEY,
                titular TEXT NOT NULL,
                saldo REAL NOT NULL DEFAULT 0,
                fecha_apertura TEXT NOT NULL DEFAULT ''
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS movimientos(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                numero_cuenta TEXT NOT NULL,
                tipo TEXT NOT NULL,
                importe REAL NOT NULL,
                saldo REAL NOT NULL,
                fecha TEXT NOT NULL,
                FOREIGN KEY(numero_cuenta)
                REFERENCES cuentas(numero)
            )
        """)

        self.conexion.commit()

    # =====================================================
    # VALIDAR IMPORTE
    # =====================================================
    def validar_importe(self, texto):

        texto = texto.strip().replace(",", ".")

        if texto == "":
            raise ValueError("Introduzca un importe.")

        try:
            importe = Decimal(texto)

        except InvalidOperation:
            raise ValueError(
                "Introduzca un importe numérico válido."
            )

        if not importe.is_finite() or importe <= 0:
            raise ValueError(
                "El importe debe ser mayor que cero."
            )

        if importe != importe.quantize(Decimal("0.01")):
            raise ValueError(
                "El importe permite máximo dos decimales."
            )

        return float(importe)

    # =====================================================
    # ABRIR CUENTA
    # =====================================================
    def abrir_cuenta(self):

        titular = " ".join(
            self.txt_titular.get().strip().split()
        )

        if titular == "" or not any(
            letra.isalpha() for letra in titular
        ):
            messagebox.showwarning(
                "Advertencia",
                "Introduzca el nombre completo del titular."
            )
            return

        # Generar número de cuenta único
        numero = None

        for intento in range(100):

            posible = str(
                secrets.randbelow(900000) + 100000
            )

            self.cursor.execute(
                "SELECT numero FROM cuentas WHERE numero = ?",
                (posible,)
            )

            if self.cursor.fetchone() is None:
                numero = posible
                break

        if numero is None:
            messagebox.showerror(
                "Error",
                "No fue posible generar un número de cuenta."
            )
            return

        try:

            fecha = datetime.now().strftime(
                "%d/%m/%Y %H:%M:%S"
            )

            # Detectar si la base de datos tiene fecha_apertura
            self.cursor.execute("PRAGMA table_info(cuentas)")
            columnas = [
                columna[1]
                for columna in self.cursor.fetchall()
            ]

            with self.conexion:

                if "fecha_apertura" in columnas:

                    self.cursor.execute(
                        """
                        INSERT INTO cuentas
                        (numero, titular, saldo, fecha_apertura)
                        VALUES (?, ?, ?, ?)
                        """,
                        (numero, titular, 0.00, fecha)
                    )

                else:

                    self.cursor.execute(
                        """
                        INSERT INTO cuentas
                        (numero, titular, saldo)
                        VALUES (?, ?, ?)
                        """,
                        (numero, titular, 0.00)
                    )

            # Actualizar campos
            self.txt_cuenta.delete(0, tk.END)
            self.txt_cuenta.insert(0, numero)

            self.txt_titular.delete(0, tk.END)

            self.lbl_saldo.config(text="$0.00")

            self.lbl_titular_cuenta.config(
                text=f"Titular de la cuenta: {titular}"
            )

            self.mostrar_movimientos()

            messagebox.showinfo(
                "Cuenta",
                f"Cuenta creada correctamente\n"
                f"Número: {numero}\n"
                f"Titular: {titular}\n"
                f"Saldo inicial: $0.00"
            )

        except sqlite3.Error as error:

            messagebox.showerror(
                "Error de base de datos",
                str(error)
            )

    # =====================================================
    # BUSCAR CUENTA
    # =====================================================
    def buscar_cuenta(self):

        numero = self.txt_cuenta.get().strip()

        if numero == "":
            messagebox.showwarning(
                "Advertencia",
                "Introduzca el número de cuenta."
            )
            return

        try:

            self.cursor.execute(
                """
                SELECT numero, titular, saldo
                FROM cuentas
                WHERE numero = ?
                """,
                (numero,)
            )

            cuenta = self.cursor.fetchone()

            if cuenta:

                self.lbl_titular_cuenta.config(
                    text=f"Titular de la cuenta: {cuenta[1]}"
                )

                self.lbl_saldo.config(
                    text=f"${cuenta[2]:,.2f}"
                )

                self.mostrar_movimientos()

                messagebox.showinfo(
                    "Cuenta encontrada",
                    f"Titular: {cuenta[1]}\n"
                    f"Número: {cuenta[0]}\n"
                    f"Saldo: ${cuenta[2]:,.2f}"
                )

            else:

                self.lbl_titular_cuenta.config(
                    text="Titular de la cuenta: --"
                )

                self.lbl_saldo.config(text="$0.00")

                self.limpiar_tabla()

                messagebox.showwarning(
                    "Buscar",
                    "La cuenta no existe."
                )

        except sqlite3.Error as error:

            messagebox.showerror(
                "Error de búsqueda",
                str(error)
            )

    # =====================================================
    # DEPOSITAR DINERO
    # =====================================================
    def depositar(self):

        numero = self.txt_cuenta.get().strip()

        if numero == "":
            messagebox.showwarning(
                "Advertencia",
                "Introduzca el número de cuenta."
            )
            return

        try:

            importe = self.validar_importe(
                self.txt_importe.get()
            )

            self.cursor.execute(
                "SELECT titular, saldo FROM cuentas WHERE numero = ?",
                (numero,)
            )

            cuenta = self.cursor.fetchone()

            if cuenta is None:
                messagebox.showerror(
                    "Error",
                    "La cuenta no existe."
                )
                return

            titular, saldo = cuenta

            nuevo_saldo = round(saldo + importe, 2)

            fecha = datetime.now().strftime(
                "%d/%m/%Y %H:%M:%S"
            )

            # Guardar saldo y movimiento en una transacción
            with self.conexion:

                self.cursor.execute(
                    """
                    UPDATE cuentas
                    SET saldo = ?
                    WHERE numero = ?
                    """,
                    (nuevo_saldo, numero)
                )

                self.cursor.execute(
                    """
                    INSERT INTO movimientos
                    (numero_cuenta, tipo, importe, saldo, fecha)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        numero,
                        "Depósito",
                        importe,
                        nuevo_saldo,
                        fecha
                    )
                )

            self.lbl_titular_cuenta.config(
                text=f"Titular de la cuenta: {titular}"
            )

            self.lbl_saldo.config(
                text=f"${nuevo_saldo:,.2f}"
            )

            self.txt_importe.delete(0, tk.END)

            self.mostrar_movimientos()

            messagebox.showinfo(
                "Depósito",
                f"Depósito realizado correctamente\n"
                f"Nuevo saldo: ${nuevo_saldo:,.2f}"
            )

        except ValueError as error:

            messagebox.showerror(
                "Importe inválido",
                str(error)
            )

        except sqlite3.Error as error:

            messagebox.showerror(
                "Error de base de datos",
                str(error)
            )

    # =====================================================
    # RETIRAR DINERO
    # =====================================================
    def retirar(self):

        numero = self.txt_cuenta.get().strip()

        if numero == "":
            messagebox.showwarning(
                "Advertencia",
                "Introduzca el número de cuenta."
            )
            return

        try:

            importe = self.validar_importe(
                self.txt_importe.get()
            )

            self.cursor.execute(
                "SELECT titular, saldo FROM cuentas WHERE numero = ?",
                (numero,)
            )

            cuenta = self.cursor.fetchone()

            if cuenta is None:
                messagebox.showerror(
                    "Error",
                    "La cuenta no existe."
                )
                return

            titular, saldo = cuenta

            if importe > saldo:
                messagebox.showwarning(
                    "Saldo insuficiente",
                    f"No cuenta con saldo suficiente.\n"
                    f"Saldo disponible: ${saldo:,.2f}"
                )
                return

            nuevo_saldo = round(saldo - importe, 2)

            fecha = datetime.now().strftime(
                "%d/%m/%Y %H:%M:%S"
            )

            # Guardar saldo y movimiento en una transacción
            with self.conexion:

                self.cursor.execute(
                    """
                    UPDATE cuentas
                    SET saldo = ?
                    WHERE numero = ?
                    """,
                    (nuevo_saldo, numero)
                )

                self.cursor.execute(
                    """
                    INSERT INTO movimientos
                    (numero_cuenta, tipo, importe, saldo, fecha)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        numero,
                        "Retiro",
                        importe,
                        nuevo_saldo,
                        fecha
                    )
                )

            self.lbl_titular_cuenta.config(
                text=f"Titular de la cuenta: {titular}"
            )

            self.lbl_saldo.config(
                text=f"${nuevo_saldo:,.2f}"
            )

            self.txt_importe.delete(0, tk.END)

            self.mostrar_movimientos()

            messagebox.showinfo(
                "Retiro",
                f"Retiro realizado correctamente\n"
                f"Nuevo saldo: ${nuevo_saldo:,.2f}"
            )

        except ValueError as error:

            messagebox.showerror(
                "Importe inválido",
                str(error)
            )

        except sqlite3.Error as error:

            messagebox.showerror(
                "Error de base de datos",
                str(error)
            )

    # =====================================================
    # MOSTRAR MOVIMIENTOS
    # =====================================================
    def mostrar_movimientos(self):

        # Limpiar tabla
        self.limpiar_tabla()

        numero = self.txt_cuenta.get().strip()

        if numero == "":
            return

        try:

            self.cursor.execute(
                """
                SELECT fecha, tipo, importe, saldo
                FROM movimientos
                WHERE numero_cuenta = ?
                ORDER BY id
                """,
                (numero,)
            )

            registros = self.cursor.fetchall()

            for registro in registros:

                self.tabla.insert(
                    "",
                    tk.END,
                    values=(
                        registro[0],
                        registro[1],
                        f"${registro[2]:,.2f}",
                        f"${registro[3]:,.2f}"
                    )
                )

        except sqlite3.Error as error:

            messagebox.showerror(
                "Error",
                f"No fue posible cargar el historial.\n{error}"
            )

    # =====================================================
    # LIMPIAR TABLA
    # =====================================================
    def limpiar_tabla(self):

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

    # =====================================================
    # LIMPIAR CAMPOS
    # =====================================================
    def limpiar(self):

        self.txt_titular.delete(0, tk.END)
        self.txt_cuenta.delete(0, tk.END)
        self.txt_importe.delete(0, tk.END)

        self.lbl_saldo.config(text="$0.00")

        self.lbl_titular_cuenta.config(
            text="Titular de la cuenta: --"
        )

        self.limpiar_tabla()

    # =====================================================
    # SALIR
    # =====================================================
    def salir(self):

        respuesta = messagebox.askyesno(
            "Salir",
            "¿Desea salir del sistema bancario?"
        )

        if respuesta:

            self.conexion.close()
            self.ventana.destroy()


# =====================================================
# PROGRAMA PRINCIPAL
# =====================================================
if __name__ == "__main__":

    ventana = tk.Tk()

    aplicacion = BancoApp(ventana)

    ventana.mainloop()
