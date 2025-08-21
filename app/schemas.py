from pydantic import BaseModel
from datetime import datetime


class FileBase(BaseModel):
	filename: str
	status: str
	progress: int
	created_at: datetime

	class Config:
		orm_mode = True


class FileResponse(FileBase):
	id: int
	path: str


