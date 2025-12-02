import psycopg2
 
DB_URL ="postgresql://postgres.rrsziwrldumjlxxyybeo:Saif%40uddin99@aws-1-ap-south-1.pooler.supabase.com:5432/postgres"
 
def get_conn():
    conn = psycopg2.connect(DB_URL)
    return conn 