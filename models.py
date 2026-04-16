from sqlalchemy import create_engine,Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()

connection_string = "mysql+mysqlconnector://root:1234@localhost:3306/pelicula_db"
engine = create_engine(connection_string, echo=True)

SessionLocal = sessionmaker(bind=engine)

class Categoria(Base):
    __tablename__='categoria'

    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)

    peliculas = relationship("Pelicula", back_populates="categoria")

class Pelicula(Base):
    __tablename__ = 'pelicula'

    id = Column(Integer, primary_key=True)
    titulo = Column(String(100), nullable=False)

    categoria_id = Column (Integer, ForeignKey('categoria.id'))

    categoria = relationship("Categoria", back_populates="peliculas")

Base.metadata.create_all(engine)