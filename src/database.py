from sqlalchemy import create_engine, Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()

dish_ingredients = Table(
    'dish_ingredients', Base.metadata,
    Column('dish_id', Integer, ForeignKey('dishes.id'), primary_key=True),
    Column('ingredient_id', Integer, ForeignKey('ingredients.id'), primary_key=True)
)

class Dish(Base):
    __tablename__ = 'dishes'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    ingredients = relationship("Ingredient", secondary=dish_ingredients, back_populates="dishes")

class Ingredient(Base):
    __tablename__ = 'ingredients'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    dishes = relationship("Dish", secondary=dish_ingredients, back_populates="ingredients")


engine = create_engine('sqlite:///Tabkhat.db')
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()
