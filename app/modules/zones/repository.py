from sqlalchemy.orm import session
from app.modules.zones.models import Zone
from sqlalchemy import select


class ZoneRepository:
    def __init__(self,db:session):
        self.db = db
        
    # CREATE : ajouter une nouvelle zone
    def create(self ,zone :Zone)-> Zone:
        self.db.add(zone)
        self.db.flush(objects=None)
        return zone
    
    # READ : récupérer une zone par son ID
    def get_by_id(self , zone_id:int)->Zone|None:
        statement =select(Zone).where(Zone.id == zone_id)
        return self.db.scalar(statement)
    
    # READ : récupérer une zone par son code postal
    def get_by_code_postal(self ,zone_code_postal :int)->Zone|None:
        statement =select(Zone).where(Zone.code_postal == zone_code_postal)
        return self.db.scalar(statement)
    
    # READ : récupérer toutes les zones
    def get_all_zone(self ,skip=0 ,limit=100)->list[Zone]:
        statement =(
            select(Zone)
            .offset(skip)
            .limit(limit)
            .order_by(Zone.id)
        )
        return list(self.db.scalars(statement).all())
       
    # Vérifier si un code postal existe
    def verify_code_postal(self ,zone_code_postal :str)->bool:
        statment =(
            select(Zone.id)
            .where(Zone.code_postal == zone_code_postal)
        ) 
        return self.db.scalar(statment) is not None
    
    # UPDATE : modifier une zone existante
    def update(self ,zone :Zone)->Zone:
        self.db.flush()
        return zone
    
    # DELETE : supprimer une zone
    def delete(self ,zone:Zone)->Zone:
        self.db.delete(zone)
        self.db.flush()
