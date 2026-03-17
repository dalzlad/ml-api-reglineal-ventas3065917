def prepare_data(df): 
 
   X = df[["Publicidad"]] #Variable predictora.
   y = df["Venta"] #Variable a predecir
 
   return X, y