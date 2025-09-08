# start_app.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from web_endpoints.endpoints import router  # Import the router
import uvicorn

def create_app() -> FastAPI:
    """
    Create and configure a FastAPI application instance.
    """
    app = FastAPI(
        title="FastAPI App",
        description="API backend with CORS and middleware setup",
        version="1.0.0",
    )

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # add the origins which needs to be allowed here
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Register routes from routes.py
    app.include_router(router, prefix="/api", tags=["API"])

    return app


# This is the entry point for running with uvicorn
app = create_app()

if __name__=='__main__':
    
    # uvicorn.run("start_app:app",reload=True)
    uvicorn.run("start_app:app", host="127.0.0.1", port=8000, reload=True)
