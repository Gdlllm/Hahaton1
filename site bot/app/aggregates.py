from fastapi import APIRouter
from sqlalchemy import text
from .db import SessionLocal

router = APIRouter(prefix="/api")

@router.get("/agg")
def agg():
    sql_routes = text('''
        select coalesce(tuple_object,'') as route, count(*) as cnt
        from llm_results
        where tuple_object is not null and tuple_object <> ''
        group by 1 order by cnt desc limit 10
    ''')
    sql_priority = text('''
        select priority, count(*) as cnt
        from llm_results
        group by 1
        order by 2 desc
    ''')
    sql_aspect = text('''
        select tuple_aspect as aspect, count(*) as cnt
        from llm_results
        where tuple_aspect is not null and tuple_aspect <> ''
        group by 1 order by 2 desc
    ''')
    with SessionLocal() as s:
        routes = [{"route": r.route, "count": int(r.cnt)} for r in s.execute(sql_routes)]
        pr = [{"priority": r.priority, "count": int(r.cnt)} for r in s.execute(sql_priority)]
        asp = [{"aspect": r.aspect, "count": int(r.cnt)} for r in s.execute(sql_aspect)]
        total = sum(x["count"] for x in pr)
    return {
        "routes_top": routes,
        "priority_distribution": pr,
        "aspect_frequency": asp,
        "meta": {"time_window": None, "total_complaints": total}
    }
