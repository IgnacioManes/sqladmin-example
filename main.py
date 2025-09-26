
from fastapi import FastAPI
from sqladmin import Admin, ModelView
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, create_engine, Enum, ForeignKey
from sqlalchemy.orm import declarative_base
import enum
from markupsafe import Markup

Base = declarative_base()
engine = create_engine(
    "sqlite:///example.db",
    connect_args={"check_same_thread": False},
)

class MyEnum(enum.Enum):
    one = 1
    two = 2
    three = 3

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    type =  Column(Enum(MyEnum))
    file_url = Column(String) 

class UserAdmin(ModelView, model=User):

    column_list = [User.id, User.name, User.type, User.file_url]
    column_formatters = {'file_url': 
        lambda  m, p: Markup('<a href="%s" target="_blank">%s</a>' % (m.file_url, m.file_url))
        }


Base.metadata.create_all(engine)  # Create tables

app = FastAPI()
admin = Admin(app, engine)
admin.add_view(UserAdmin)

