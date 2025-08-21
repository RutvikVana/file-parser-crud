from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from .db import Base


class File(Base):
	__tablename__ = "files"

	id = Column(Integer, primary_key=True, index=True)
	filename = Column(String, index=True)
	status = Column(String, default="uploading")   # uploading, processing, ready, failed
	progress = Column(Integer, default=0)
	created_at = Column(DateTime, default=datetime.utcnow)
	path = Column(String, nullable=False)   # where the file is stored


