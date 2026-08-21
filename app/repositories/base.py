class Repository:
    def __init__(self,db,model): self.db=db; self.model=model
    def get(self,id): return self.db.get(self.model,id)
    def list(self,offset=0,limit=100): return self.db.query(self.model).offset(offset).limit(limit).all()
    def add(self,obj): self.db.add(obj); self.db.flush(); return obj
    def delete(self,obj): self.db.delete(obj)
