from models import Pelicula
from sqlalchemy.orm import Session

class PeliculaDAO:

    def __init__(self, db: Session):
        self.db = db

    # Crear pelicula
    def crear(self, titulo, categoria_id):
        nueva = Pelicula(
            titulo=titulo,
            categoria_id=categoria_id
        )
        self.db.add(nueva)
        self.db.commit()
        self.db.refresh(nueva)
        return nueva
    
    # Obtener todas
    def obtener_todas(self):
        return self.db.query(Pelicula).all()





