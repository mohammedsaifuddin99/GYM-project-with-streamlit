from fastapi import APIRouter
from utils import get_conn
from fastapi.responses import JSONResponse
 
router = APIRouter(tags=['Payments'])
 
@router.get('/payments')
def get_payments():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute( 'select * from payments')
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return {'payment_id,member_id,amount,payment_date,method':rows}
 
@router.get('/payment_per_person')
def get_payments(member_id:int):
    conn = get_conn()
    cur = conn.cursor()
    query = 'select * from payments where member_id= %s'
    values = (member_id,)
    cur.execute(query, values)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return {'message':rows}