from fastapi import FastAPI

app = FastAPI(
    title="AI Knowledge Assistant",
    version="0.0.1",
)

@app.get("/")
async def root() -> dict[str,str]:
    return {
        "message" : "AI knowledge assistant API"
    }
                         
