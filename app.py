from fastapi import FastAPI
app=FastAPI(title='kre8tive-master')
@app.get('/api/health')
def h(): return {'status':'ok','node':'kre8tive-master'}
