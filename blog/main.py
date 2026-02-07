from fastapi import FastAPI
import uvicorn
import models

from database import engine

from routers import blog, user, auth



models.Base.metadata.create_all(engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(blog.router)
app.include_router(user.router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)