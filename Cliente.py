from models import SessionLocal
from CategoriaDAO import CategoriaDAO
from PeliculaDAO import PeliculaDAO

#Crear sesión
session = SessionLocal()

#Crear DAO
categoriaDao = CategoriaDAO(session)
peliculaDao = PeliculaDAO(session) 

def run():
    while True:
        print("\n===MENÚ===")
        print("1. Crear categoria")
        print("2. Crear pelicula")
        print("3. Ver peliculas")
        print("4. Salir")

        opcion = input("Seleccione:")

        if opcion == "1":
            nombre = input("Nombre de la categoria: ")
            categoriaDao.crear(nombre)
            print("Categoria creada.")

        elif opcion =="2":
            titulo = input("Titulo de la pelicula: ")

            #Mostrar categorias disponibles 
            categorias = categoriaDao.obtener_todas()
            for c in categorias:
                print(f"{c.id} - {c.nombre}")

            categoria_id = int (input("Seleccione el ID de la categoria: "))

            peliculaDao.crear(titulo, categoria_id)
            print("Pelicula ceada.")

        elif opcion == "3":
            peliculas = peliculaDao.obtener_todas()

            for p in peliculas:
                print(f"ID: {p.id} - {p.titulo} - {p.categoria.nombre} - (cat ID: {p.categoria.id})")

        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción inválida")
            
if __name__ == "__main__":
    run()

