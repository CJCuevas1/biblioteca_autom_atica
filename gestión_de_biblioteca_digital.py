#PROGRAMA_DE_GESTIÓN_DE_BIBLIOTECA
class Libro:
    """
    Clase que representa un libro en la biblioteca digital.
    Utiliza tuplas para almacenar autor y título (atributos inmutables).
    """
    def __init__(self, titulo, autor, categoria, isbn):
        self._titulo = (titulo,)  # Tupla inmutable para título
        self._autor = (autor,)    # Tupla inmutable para autor
        self.categoria = categoria
        self.isbn = isbn

    @property
    def titulo(self):
        """Retorna el título del libro desde la tupla"""
        return self._titulo[0]

    @property
    def autor(self):
        """Retorna el autor del libro desde la tupla"""
        return self._autor[0]

    def __str__(self):
        """Representación en cadena del libro"""
        return f"'{self.titulo}' por {self.autor} (Categoría: {self.categoria}, ISBN: {self.isbn})"


class Usuario:
    """
    Clase que representa un usuario de la biblioteca.
    Mantiene una lista de libros actualmente prestados.
    """
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []  # Lista de objetos Libro prestados

    def prestar_libro(self, libro):
        """Añade un libro a la lista de libros prestados del usuario"""
        self.libros_prestados.append(libro)

    def devolver_libro(self, isbn):
        """
        Remueve un libro de la lista de prestados basado en el ISBN.
        Retorna True si el libro fue encontrado y removido, False caso contrario.
        """
        for libro in self.libros_prestados:
            if libro.isbn == isbn:
                self.libros_prestados.remove(libro)
                return True
        return False

    def listar_libros_prestados(self):
        """Retorna una lista con la representación en cadena de todos los libros prestados"""
        return [str(libro) for libro in self.libros_prestados]

    def __str__(self):
        """Representación en cadena del usuario"""
        return f"Usuario: {self.nombre} (ID: {self.id_usuario})"


class Biblioteca:
    """
    Clase principal que gestiona la biblioteca digital.
    Utiliza diccionarios para búsquedas eficientes y conjuntos para IDs únicos.
    """
    def __init__(self):
        self.libros = {}      # Diccionario: ISBN -> Objeto Libro
        self.usuarios = {}    # Diccionario: ID Usuario -> Objeto Usuario
        self.ids_usuarios = set()  # Conjunto para garantizar IDs únicos

    
    def anadir_libro(self, libro):
        """
        Añade un libro a la biblioteca.
        Retorna True si se añadió exitosamente, False si ya existe.
        """
        if libro.isbn in self.libros:
            print(f"Error: El libro con ISBN {libro.isbn} ya existe en la biblioteca.")
            return False
        self.libros[libro.isbn] = libro
        print(f"Libro '{libro.titulo}' añadido exitosamente.")
        return True

    def quitar_libro(self, isbn):
        """
        Remueve un libro de la biblioteca basado en el ISBN.
        Retorna True si se removió exitosamente, False si no existe.
        """
        if isbn in self.libros:
            libro_removido = self.libros[isbn]
            del self.libros[isbn]
            print(f"Libro '{libro_removido.titulo}' removido exitosamente.")
            return True
        print(f"Error: No se encontró un libro con ISBN {isbn}.")
        return False

    
    def registrar_usuario(self, usuario):
        """
        Registra un nuevo usuario en la biblioteca.
        Retorna True si se registró exitosamente, False si el ID ya existe.
        """
        if usuario.id_usuario in self.ids_usuarios:
            print(f"Error: Ya existe un usuario con ID {usuario.id_usuario}.")
            return False
        self.usuarios[usuario.id_usuario] = usuario
        self.ids_usuarios.add(usuario.id_usuario)
        print(f"Usuario '{usuario.nombre}' registrado exitosamente.")
        return True

    def dar_de_baja_usuario(self, id_usuario):
        """
        Da de baja un usuario de la biblioteca.
        Retorna True si se dio de baja exitosamente, False si no existe.
        """
        if id_usuario in self.usuarios:
            usuario_removido = self.usuarios[id_usuario]
            del self.usuarios[id_usuario]
            self.ids_usuarios.remove(id_usuario)
            print(f"Usuario '{usuario_removido.nombre}' dado de baja exitosamente.")
            return True
        print(f"Error: No se encontró un usuario con ID {id_usuario}.")
        return False

    
    def prestar_libro(self, id_usuario, isbn):
        """
        Presta un libro a un usuario específico.
        Retorna True si el préstamo fue exitoso, False caso contrario.
        """
        if id_usuario not in self.usuarios:
            print(f"Error: Usuario con ID {id_usuario} no encontrado.")
            return False
        if isbn not in self.libros:
            print(f"Error: Libro con ISBN {isbn} no encontrado.")
            return False
        
        usuario = self.usuarios[id_usuario]
        libro = self.libros[isbn]
        
        # Comprobar si el libro ya está prestado a alguien
        for user in self.usuarios.values():
            for libro_prestado in user.libros_prestados:
                if libro_prestado.isbn == isbn:
                    print(f"Error: El libro '{libro.titulo}' ya está prestado a {user.nombre}.")
                    return False
        
        usuario.prestar_libro(libro)
        print(f"Libro '{libro.titulo}' prestado a {usuario.nombre}.")
        return True

    def devolver_libro(self, id_usuario, isbn):
        """
        Procesa la devolución de un libro por parte de un usuario.
        Retorna True si la devolución fue exitosa, False caso contrario.
        """
        if id_usuario not in self.usuarios:
            print(f"Error: Usuario con ID {id_usuario} no encontrado.")
            return False
        
        usuario = self.usuarios[id_usuario]
        if usuario.devolver_libro(isbn):
            libro = self.libros.get(isbn)
            if libro:
                print(f"Libro '{libro.titulo}' devuelto por {usuario.nombre}.")
            return True
        else:
            print(f"Error: El usuario no tiene prestado un libro con ISBN {isbn}.")
            return False

    
    def buscar_libros(self, texto):
        """
        Busca libros por título, autor o categoría.
        Retorna una lista de libros que coinciden con el criterio de búsqueda.
        """
        resultados = []
        texto = texto.lower()
        for libro in self.libros.values():
            if (texto in libro.titulo.lower() or 
                texto in libro.autor.lower() or 
                texto in libro.categoria.lower()):
                resultados.append(libro)
        return resultados

    def listar_libros_prestados_usuario(self, id_usuario):
        """
        Lista todos los libros prestados a un usuario específico.
        Retorna una lista con la representación en cadena de los libros.
        """
        if id_usuario in self.usuarios:
            return self.usuarios[id_usuario].listar_libros_prestados()
        print(f"Error: Usuario con ID {id_usuario} no encontrado.")
        return []

    
    def mostrar_catalogo(self):
        """Muestra todos los libros disponibles en la biblioteca"""
        if not self.libros:
            print("El catálogo de la biblioteca está vacío.")
            return
        
        print("\n=== CATÁLOGO DE LIBROS ===")
        for libro in self.libros.values():
            print(f"- {libro}")

    def mostrar_usuarios(self):
        """Muestra todos los usuarios registrados"""
        if not self.usuarios:
            print("No hay usuarios registrados en la biblioteca.")
            return
        
        print("\n=== USUARIOS REGISTRADOS ===")
        for usuario in self.usuarios.values():
            print(f"- {usuario}")



def mostrar_menu():
    """Muestra el menú de opciones al usuario."""
    print("\n-_- MENÚ DE LA BIBLIOTECA -_-")
    print("1. Añadir un nuevo libro")
    print("2. Registrar un nuevo usuario")
    print("3. Prestar un libro")
    print("4. Devolver un libro")
    print("5. Buscar libros")
    print("6. Mostrar catálogo de libros")
    print("7. Mostrar usuarios registrados")
    print("8. Mostrar libros prestados por un usuario")
    print("9. Salir")
    print("-----------------------------")

def main():
    """Función principal que ejecuta el bucle interactivo."""
    biblioteca = Biblioteca()
    print("=== BIENVENIDO AL SISTEMA DE GESTIÓN DE BIBLIOTECA DIGITAL ===")

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            print("\n--- Añadir Nuevo Libro ---")
            titulo = input("Título del libro: ")
            autor = input("Autor del libro: ")
            categoria = input("Categoría del libro: ")
            isbn = input("ISBN del libro: ")
            nuevo_libro = Libro(titulo, autor, categoria, isbn)
            biblioteca.anadir_libro(nuevo_libro)

        elif opcion == '2':
            print("\n--- Registrar Nuevo Usuario ---")
            nombre = input("Nombre del usuario: ")
            id_usuario = input("ID del usuario (ej: USR001): ")
            nuevo_usuario = Usuario(nombre, id_usuario)
            biblioteca.registrar_usuario(nuevo_usuario)

        elif opcion == '3':
            print("\n--- Prestar Libro ---")
            id_usuario = input("ID del usuario que solicita el préstamo: ")
            isbn = input("ISBN del libro a prestar: ")
            biblioteca.prestar_libro(id_usuario, isbn)

        elif opcion == '4':
            print("\n--- Devolver Libro ---")
            id_usuario = input("ID del usuario que devuelve el libro: ")
            isbn = input("ISBN del libro a devolver: ")
            biblioteca.devolver_libro(id_usuario, isbn)

        elif opcion == '5':
            print("\n--- Buscar Libros ---")
            texto_busqueda = input("Ingrese título, autor o categoría a buscar: ")
            resultados = biblioteca.buscar_libros(texto_busqueda)
            if resultados:
                print("Resultados de la búsqueda:")
                for libro in resultados:
                    print(f"- {libro}")
            else:
                print("No se encontraron libros que coincidan con la búsqueda.")

        elif opcion == '6':
            biblioteca.mostrar_catalogo()

        elif opcion == '7':
            biblioteca.mostrar_usuarios()
            
        elif opcion == '8':
            print("\n--- Libros Prestados por Usuario ---")
            id_usuario = input("Ingrese el ID del usuario a consultar: ")
            libros_prestados = biblioteca.listar_libros_prestados_usuario(id_usuario)
            if libros_prestados:
                print(f"Libros prestados a {biblioteca.usuarios[id_usuario].nombre}:")
                for libro_str in libros_prestados:
                    print(f"- {libro_str}")
            elif id_usuario in biblioteca.usuarios:
                print("El usuario no tiene libros prestados actualmente.")
        
        elif opcion == '9':
            print("Gracias por usar el sistema de gestión de la biblioteca. ¡Hasta pronto!")
            break

        else:
            print("Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    main()
