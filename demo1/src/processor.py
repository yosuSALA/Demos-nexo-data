"""DataProcessor — carga TXT/CSV SRI, limpia, cruza facturas vs retenciones."""
from __future__ import annotations
import logging
from pathlib import Path
import pandas as pd

log = logging.getLogger(__name__)

# Columnas típicas reporte SRI (ajustar según archivo real)
COLS_FACTURA = ["RUC_EMISOR", "RAZON_SOCIAL", "CLAVE_ACCESO", "FECHA_EMISION",
                "TIPO_COMPROBANTE", "NUMERO", "VALOR_SIN_IMPUESTOS", "IVA", "IMPORTE_TOTAL"]
COLS_RETENCION = ["RUC_EMISOR", "RAZON_SOCIAL", "CLAVE_ACCESO", "FECHA_EMISION",
                  "NUMERO", "BASE_IMPONIBLE", "VALOR_RETENIDO", "DOC_SUSTENTO"]


class DataProcessor:
    def __init__(self, facturas_path: Path, retenciones_path: Path):
        self.facturas_path = facturas_path
        self.retenciones_path = retenciones_path
        self.df_fact: pd.DataFrame | None = None
        self.df_ret: pd.DataFrame | None = None

    @staticmethod
    def _leer(path: Path) -> pd.DataFrame:
        """Lee TXT SRI. Separador tab por defecto; fallback a ; y ,."""
        for sep in ("\t", ";", ","):
            try:
                df = pd.read_csv(path, sep=sep, dtype=str, encoding="utf-8", engine="python")
                if df.shape[1] > 1:
                    log.info(f"{path.name}: sep='{sep}' cols={df.shape[1]} rows={len(df)}")
                    return df
            except Exception as e:
                log.debug(f"sep={sep} fail: {e}")
        raise ValueError(f"no pude parsear {path}")

    def cargar(self) -> None:
        self.df_fact = self._leer(self.facturas_path)
        self.df_ret = self._leer(self.retenciones_path)
        self._limpiar()

    def _limpiar(self) -> None:
        for df in (self.df_fact, self.df_ret):
            df.columns = [c.strip().upper().replace(" ", "_") for c in df.columns]
        # convert montos a float
        for col in ("VALOR_SIN_IMPUESTOS", "IVA", "IMPORTE_TOTAL"):
            if col in self.df_fact.columns:
                self.df_fact[col] = pd.to_numeric(
                    self.df_fact[col].str.replace(",", ".", regex=False), errors="coerce"
                )
        for col in ("BASE_IMPONIBLE", "VALOR_RETENIDO"):
            if col in self.df_ret.columns:
                self.df_ret[col] = pd.to_numeric(
                    self.df_ret[col].str.replace(",", ".", regex=False), errors="coerce"
                )

    def analizar_ventas(self, df_ventas: pd.DataFrame) -> dict:
        """Genera KPIs rápidos de ventas para el dashboard ejecutivo."""
        df = df_ventas.copy()
        df.columns = [c.strip().upper().replace(" ", "_") for c in df.columns]
        
        # Convertir montos
        col_total = "IMPORTE_TOTAL" if "IMPORTE_TOTAL" in df.columns else "TOTAL"
        if col_total in df.columns:
            df[col_total] = pd.to_numeric(
                df[col_total].astype(str).str.replace(",", ".", regex=False), errors="coerce"
            ).fillna(0)
            
        resumen = {
            "total_ventas": df[col_total].sum(),
            "num_facturas": len(df),
            "ticket_promedio": df[col_total].mean() if len(df) > 0 else 0,
            "max_venta": df[col_total].max() if len(df) > 0 else 0
        }
        return resumen
