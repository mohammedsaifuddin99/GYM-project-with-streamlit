
from fastapi import APIRouter
from utils import get_conn
from fastapi.responses import JSONResponse
 
router = APIRouter(tags=['Attendance'])
 
@router.get('/all_attendance')
def get_attendance():
    conn = get_conn()
    cur = conn.cursor()
    query ="select m.member_id, m.name, COUNT(a.check_in) as days  from attendance a inner join members m on a.member_id  = m.member_id group by m.member_id, m.name;"
    # values = id, member_id, check_in, check_out
    cur.execute(query)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return {'message':rows}
 
 
@router.get('/attendance')
def get_attendance(member_id):
    conn = get_conn()
    cur = conn.cursor()
    query ="select * from attendance where member_id =%s"
    values = (member_id,)
    cur.execute(query,values)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return{'message':rows}
 
