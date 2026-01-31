import pandas as pd
from pathlib import Path
import logging
from src.core.config import EXCEL_FILE_PATH

# Configuración básica del logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger=logging.getLogger(__name__) #para registrar que hace mi programma mientras se ejecuta

#creamos una clase que lo que hara sera cargar y validar ciertos datos 
class TransactionProcessor:
    TRANSACTION_COLUMNS = ["Fecha", "Concepto", "Medio de Pago", "Aut.",
                           "Total cobrado", "Promocion", "Estado"] #creo una lista con las columnas que requiero para hacer el ETL
    #CONSTRUCTOR DE LA CLASE
    def __init__(self):
        self.supported_formats = ['.xlsx', '.xls', '.csv']
    
    #METODOS DE LA CLASE

    def process_file(self, file_path: Path = EXCEL_FILE_PATH) -> pd.DataFrame: #aqui lo que hago es crear un paramwtro que use la clase path para accerde a la ruta del archivo

        df = self.load_file(file_path)
        logger.info(f"Archivo '{file_path}' cargado y validado exitosamente.")
        return df

    def load_file(self, file_path: Path) -> pd.DataFrame:
        """Carga archivo Excel o CSV y valida columnas"""
        path = Path(file_path) # cadena que devuelve la ruta especifica del archivo

        if not path.exists():
            raise FileNotFoundError(f"El archivo '{path}' no existe.") #si el archivo no existe mandoa un mensaje
        if path.suffix.lower() not in self.supported_formats: #si sufijo no contiene alguno de los formatos declarados mandara un error 
            raise ValueError(f"Formato no soportado: {path.suffix}")
        
        try:
            if path.suffix == '.csv': #si el archivo cumple con alguno de los formatos lo almacenaremos en una variable para usar con pandas 
                df = pd.read_csv(path, encoding="utf-8-sig")
            else:
                df = pd.read_excel(path)
        except Exception as e:
            logger.error(f"Error al leer el archivo: {e}")
            raise ValueError(f"No se pudo leer el archivo:{e}")


        if df.empty: #si el DF esta vacio lanzara un mensaje de error de valor 
            raise ValueError("El archivo está vacío.")

        df.columns = df.columns.str.strip()  # Limpia espacios en nombres de columna
        self._validate_columns(df)
        return df

    def _validate_columns(self, df: pd.DataFrame):
        """Valida que el DataFrame contenga las columnas requeridas"""
        missing_columns = [col for col in self.TRANSACTION_COLUMNS if col not in df.columns] #creo una variable que va iterar la lista de las columnas y si alguno de la lista no esta en el DF se almancenara
        if missing_columns:
            raise ValueError(f"Faltan las siguientes columnas: {missing_columns}\n") #mostramos las columnas faltantes de nuestra lista 

        logger.debug(f"Columnas validadas correctamente:{self.TRANSACTION_COLUMNS}")

# Instancia global para usar en otros módulos
Transaction_Processor = TransactionProcessor() #siempre debo colocarle el () ya que asi puedo acceder a los metodos de la clase
