from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session
import shutil, os, threading
from . import db, crud, parser, models


router = APIRouter()


def get_db():
	database = db.SessionLocal()
	try:
		yield database
	finally:
		database.close()


@router.post("/files")
def upload_file(file: UploadFile = File(...), database: Session = Depends(get_db)):
	save_path = f"uploads/{file.filename}"
	os.makedirs("uploads", exist_ok=True)
	with open(save_path, "wb") as buffer:
		shutil.copyfileobj(file.file, buffer)

	db_file = crud.create_file(database, filename=file.filename, path=save_path)

	# background parsing in separate thread
	def background_parse():
		def update_progress(p):
			db_file.progress = p
			db_file.status = "processing"
			database.add(db_file)
			database.commit()

		try:
			parser.parse_csv(save_path, update_progress)
			db_file.status = "ready"
			db_file.progress = 100
		except Exception as e:
			db_file.status = "failed"
		database.add(db_file)
		database.commit()

	threading.Thread(target=background_parse).start()

	return {"file_id": db_file.id, "status": db_file.status}


@router.get("/files/{file_id}/progress")
def check_progress(file_id: int, database: Session = Depends(get_db)):
	file = crud.get_file(database, file_id)
	if not file:
		return {"error": "File not found"}
	return {"file_id": file.id, "status": file.status, "progress": file.progress}


@router.get("/files")
def list_all_files(database: Session = Depends(get_db)):
	return crud.list_files(database)


@router.delete("/files/{file_id}")
def delete_file(file_id: int, database: Session = Depends(get_db)):
	file = crud.delete_file(database, file_id)
	if not file:
		return {"error": "File not found"}
	if os.path.exists(file.path):
		os.remove(file.path)
	return {"message": "File deleted"}


