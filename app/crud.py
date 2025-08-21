from sqlalchemy.orm import Session
from . import models


def create_file(db: Session, filename: str, path: str):
	db_file = models.File(filename=filename, path=path)
	db.add(db_file)
	db.commit()
	db.refresh(db_file)
	return db_file


def get_file(db: Session, file_id: int):
	return db.query(models.File).filter(models.File.id == file_id).first()


def list_files(db: Session):
	return db.query(models.File).all()


def delete_file(db: Session, file_id: int):
	file = get_file(db, file_id)
	if file:
		db.delete(file)
		db.commit()
	return file


