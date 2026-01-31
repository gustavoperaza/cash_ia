from fastapi import APIRouter, HTTPException, Query
from datetime import date
from pandas import DataFrame
from src.services.analytics_service import AnalyticsService
from src.services.transaction_service import obtener_df_transformado # es una función

#MINI TABLERO DE RUTAS 
router = APIRouter(prefix="/analytics", tags=["Analytics"]) #prefix es para decirle a todas las rutas que le antepondremos analytics , tags es solo para swagger 


def resumen_general():
    #df= obtener_df_transformado()
    return AnalyticsService.resumen_general()  # ya es dict, no necesita .to_dict

@router.get("/ingresos/concepto")
def ingresos_concepto():
    #df= obtener_df_transformado()
    return AnalyticsService.ingresos_auth_concepto().reset_index().to_dict(orient="records")

@router.get("/ingresos/metodo_pago")
def ingresos_metodo():
    #df= obtener_df_transformado()
    return AnalyticsService.ingresos_auth_metod().reset_index().to_dict(orient="records")

@router.get("/ingresos/dia")
def ingresos_dia(start_date:date=Query(None), end_date: date=Query(None)):
    #df= obtener_df_transformado()
    if start_date and end_date and start_date> end_date:
        raise HTTPException(status_code=400, detail="start no puede ser mayor a end_date")
    
    try: 
        data=AnalyticsService.ingresos_auth_dia(start_date,end_date)
        return data.reset_index().to_dict(orient="records")
    except Exception as e:
        raise HTTPException (status_code=500, detail=f"Error interno:{str(e)}")
