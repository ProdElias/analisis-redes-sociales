# Script que asume el CSV con columnas: 'RED SOCIAL','CONCEPTO','AÑO','ENERO',...,'DICIEMBRE'
import pandas as pd, numpy as np
df = pd.read_csv('datos_redes_sociales.csv')
months = ['ENERO','FEBRERO','MARZO','ABRIL','MAYO','JUNIO']
def series_for(df, platform_name, concepto_keyword):
    col_map = {c.lower(): c for c in df.columns}
    red_col = col_map.get('red social'); con_col = col_map.get('concepto')
    df['__red_l'] = df[red_col].astype(str).str.lower().str.strip()
    df['__con_l'] = df[con_col].astype(str).str.lower().str.strip()
    mask = df['__red_l'].str.contains(platform_name.lower()) & df['__con_l'].str.contains(concepto_keyword.lower())
    sub = df.loc[mask, months]
    if sub.empty:
        raise KeyError('No encontrado')
    ser = sub.iloc[0].astype(str).replace({'':np.nan})
    ser = pd.to_numeric(ser.str.replace(',',''), errors='coerce')
    return ser
