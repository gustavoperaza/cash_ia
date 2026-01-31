import pandas as pd
from fastapi import HTTPException
from src.services.transaction_service import obtener_df_transformado

class AnalyticsService:

    @staticmethod

    def resumen_general()-> dict:
        try:
            df=obtener_df_transformado() #necesito llamar a la funcion colocando ()
            total_transacciones = len(df)
            total_ingresos =df.loc[df["Aut."].notna(), "Total cobrado"].sum() #solo sumaremos los importes con autorizacion
            transacciones_exitosas= df["Aut."].notna().sum() #solo sumaremos las transacciones que tienen autorizacion
            transacciones_fallidas = df ["Aut."].isna().sum() #solo sumaremos las transacciones sin autorizacion 

            return {

                "total_transacciones": int(total_transacciones),
                "total_ingresos": float(total_ingresos),
                "transacciones_exitosas": int(transacciones_exitosas),
                "transacciones_canceladas": int(transacciones_fallidas)
            }

        except Exception as e:
            raise HTTPException(status_code=500 , detail=f"Error en resumen_general:{str(e)}")
        
    @staticmethod

    def ingresos_auth_concepto(concepto:str= None) -> pd.DataFrame:
        df=obtener_df_transformado()
        df_auth= df[df["Aut."].notna()]

        if concepto:
            concepto=concepto.strip().capitalize()
            conceptos_validos= df_auth["Concepto"].unique().tolist()

            if concepto not in conceptos_validos:
                raise HTTPException (status_code=404, detail=f"el concepto "{concepto}" no se encuentra en las transacciones registradas")
            
            df_auth=df_auth


       """ try:
            df=obtener_df_transformado()
            #la sumatoria de los ingresos autorizados clasificados por concepto de pago (predial, multipagos)
            return (
                df[df["Aut."].notna()].groupby("Concepto")["Total cobrado"].sum().reset_index(name="total_ingresos") # se va agrupar por concepto y se calculara la metrica sobre total importe
        
            )
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error en ingresos_auth_concepto:{str(e)}")"""


    @staticmethod 
    # la sumatoria de los ingresos autorizados agrupados por medio de pago
    def ingresos_auth_metod() -> pd.DataFrame:
        try:
            df=obtener_df_transformado()
            return (
                df[df["Aut."].notna()].groupby("Medio de Pago")["Total cobrado"].sum().reset_index(name="total_ingresos")
            )
        except Exception as e:
            raise HTTPException (status_code=500, detail=f"Error en ingresos_auth_metod: {str(e)}")
                                
    @staticmethod

    def ingresos_auth_dia(start_date=None ,end_date=None) -> pd.DataFrame:
        try:
            df = obtener_df_transformado()

            # Asegurar que la columna Fecha esté en datetime
            if not pd.api.types.is_datetime64_any_dtype(df["Fecha"]):
                df["Fecha"] = pd.to_datetime(df["Fecha"], errors="coerce")

            # Filtrar solo transacciones con autorización
            df = df[df["Aut."].notna()]

            # Aplicar filtro por fechas si se proporcionan
            if start_date and end_date:
                start_ts = pd.Timestamp(start_date)
                end_ts = pd.Timestamp(end_date)
                df = df[(df["Fecha"] >= start_ts) & (df["Fecha"] <= end_ts)]

            # Agrupar por día
            resultado = (
                df.groupby(df["Fecha"].dt.date)["Total cobrado"]
                .sum()
                .reset_index(name="total_ingresos")
            )

            if resultado.empty:
                raise HTTPException(status_code=404, detail="No se encontraron registros en ese rango de fechas")

            return resultado

        except HTTPException:
            raise  # vuelve a lanzar si ya es HTTPException
        
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error en ingresos_auth_dia: {str(e)}")
        
        
        """df=obtener_df_transformado()
        if start_date and end_date:
            return (
                df[df["Aut."].notna()].groupby(df["Fecha"].dt.date)["Total cobrado"]. sum().reset_index(name="total_ingresos")# aqui lo que hago es convertir la columna de echa para que me envie solo la fecha sin la hra
                # luego groupby  agrupa por fecha  y se aplicara la metrica de la sumatoria de total importe dentro de cada grupo
            )"""