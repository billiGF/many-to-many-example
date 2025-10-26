from sqlalchemy import Table, Column, Integer, String, ForeignKey, create_engine, select
from sqlalchemy.orm import declarative_base, declared_attr, Session, relationship, query, selectinload


DATABASE_URL ='sqlite:///./db.sqlite'

class PREBASE():
    @declared_attr
    def __tablename__(self):
        return self.__name__.lower()
    
    id = Column(Integer, primary_key=True)

Base = declarative_base(cls=PREBASE)



organization_activity = Table(
    "organization_activity",
    Base.metadata,
    Column("organization_id",Integer, ForeignKey("organization.id")),
    Column("activity_id", Integer, ForeignKey("activity.id"))
)


class Organization(Base):
    name = Column(String)
    activities = relationship("Activity", secondary=organization_activity, back_populates="organizations")

    def __repr__(self):
        return self.name

class Activity(Base):
    name = Column(String)
    organizations = relationship("Organization", secondary=organization_activity, back_populates="activities")

    def __repr__(self):
        return self.name

engine = create_engine(DATABASE_URL)
session = Session(engine)
from pydantic import BaseModel
from typing import Optional

class Response(BaseModel):
    id: int
    name: Optional[str]
    


from fastapi import FastAPI

app = FastAPI()


@app.get('/')
async def get_organization_activity():
    info = session.execute(select(Organization).options(selectinload(Organization.activities))) 
    organizations = info.scalars().unique().all()
    return organizations

# activity = Activity(name='Billibi')
# organization = Organization(name='Billibi')

# organization.activities = [activity]


# info = session.query(Organization).(Organization.activities).first()
# print(info)


if __name__ == '__main__':
    Base.metadata.create_all(engine)
    # session.add(organization)
    # session.commit()

