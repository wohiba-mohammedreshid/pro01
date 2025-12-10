from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from .schemas import Telemetry
from .mqtt_consumer import process_telemetry
from . import crud, auth
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter()

@router.post('/v1/telemetry')
async def ingest_telemetry(payload: Telemetry, background_tasks: BackgroundTasks):
    background_tasks.add_task(process_telemetry, payload.dict())
    return {'status': 'accepted'}

@router.post('/v1/auth/token')
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Demo credentials - replace with real user DB in production
    if form_data.username != 'admin' or form_data.password != 'password':
        raise HTTPException(status_code=400, detail='Incorrect username or password')
    access_token = auth.create_access_token({'sub': form_data.username, 'role': 'admin'})
    return {'access_token': access_token, 'token_type': 'bearer'}

@router.get('/v1/items')
async def api_list_items(limit: int=50, offset: int=0, q: str | None = None):
    return await crud.list_items(limit=limit, offset=offset, q=q)

@router.get('/v1/items/{item_id}')
async def api_get_item(item_id: str):
    item = await crud.get_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail='Item not found')
    return item

@router.get('/v1/items/{item_id}/events')
async def api_get_item_events(item_id: str, limit: int = 50):
    return await crud.list_events_for_item(item_id, limit=limit)

@router.post('/v1/items', dependencies=[Depends(auth.get_current_user)])
async def api_create_item(payload: dict):
    new_id = await crud.create_item(payload)
    return {'id': new_id}
