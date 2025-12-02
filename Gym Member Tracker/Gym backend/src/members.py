from fastapi import APIRouter
from utils import get_conn 
from fastapi.responses import JSONResponse
 
router = APIRouter(tags=['Members'])
# ---------------- GET ALL MEMBERS ------------------ #
@router.get('/members')
def get_members():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute( 'select * from members')
    rows = cur.fetchall()
    # conn.commit() only for write operations
    cur.close()
    conn.close()
    return JSONResponse(content=[list(map(str, row)) for row in rows])

# ---------------- ADD MEMBER ------------------ #
@router.post('/addmembers')
def add_members(name, age, gender, contact, membership_type, start_date, end_date):
    conn = get_conn()
    cur = conn.cursor()
    query = "INSERT INTO members (name, age, gender, contact, membership_type, start_date, end_date) VALUES (%s, %s, %s, %s, %s, %s, %s)";
    values=( name, age, gender, contact, membership_type, start_date, end_date );
    cur.execute(query,values)
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "member  added successfully"} 
 
# ---------------- UPDATE MEMBER ------------------ #
@router.put('/updatemember')
def update_members(name, age, gender,member_id,):
    conn = get_conn()
    cur = conn.cursor()
    query = """ update members
    set name = %s, age = %s, gender = %s
    where member_id = %s"""
    values = (name, age, gender,member_id)
    cur.execute(query,values)
    conn.commit()
    cur.close()
    conn.close()
    return {'message':'UPDATED SUCCESSFULLY.'}
 
# ---------------- GET SINGLE MEMBER ------------------ #
@router.get('/singlemember')
def get_members(member_id):
    conn = get_conn()
    cur = conn.cursor()
    query = 'select * from members where member_id = %s '
    values = ( member_id,)
    cur.execute(query,values)
    rows = cur.fetchall()
    # conn.commit() only for write operations
    cur.close()
    conn.close()
    return {'message':rows}


# ---------------- DELETE MEMBER ------------------ #
@router.delete('/deletemembers')
def delete_members(member_id):
    conn = get_conn()
    cur = conn.cursor()  
    query = "delete from members where member_id = %s;"
    values = (member_id,)
    cur.execute(query,values)
    conn.commit()
    cur.close()
    conn.close()
    return {'message':'member has been deleted.'}

