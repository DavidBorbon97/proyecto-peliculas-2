from models import Categoria
from sqlalchemy.orm import Session

class CategoriaDAO:
    
    def __init__(self, db: Session):
        self.db = db

    #Crear Categoria    
    def crear(self, nombre):
        nueva = Categoria(nombre=nombre)
        self.db.add(nueva)
        self.db.commit()
        self.db.refresh(nueva)
        return nueva
    
    #Obtener todas
    def obtener_todas(self):
        return self.db.query(Categoria).all(    )
    
    #Obtener por id
    def obtener_por_id(self,id):
        return self.db.query(Categoria).filter(Categoria.id == id).first()


