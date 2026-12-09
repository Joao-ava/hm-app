from fastapi import FastAPI

app = FastAPI(title="H & M simple app",
              description="Simple ML tasks with [H & M data](https://www.kaggle.com/competitions/h-and-m-personalized-fashion-recommendations/data)")


@app.get('/health')
def health():
    return {'status': 'ok'}
