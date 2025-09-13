input <- "data_wine_missing-1.csv"
output <- "data_wine_missing_imputada_media_R.csv"


df <- read.csv(input, stringsAsFactors = FALSE)
cat("Leído:", input, "\n")
cat("Dimensiones:", dim(df)[1], "filas x", dim(df)[2], "columnas\n")

# Contar NAs
na_counts <- colSums(is.na(df))
print("Valores faltantes por columna:")
print(na_counts)

num_idx <- sapply(df, is.numeric)
cat("Columnas numéricas detectadas:\n")
print(names(df)[num_idx])

for (col in names(df)[num_idx]) {
  med <- mean(df[[col]], na.rm = TRUE)
  df[[col]][is.na(df[[col]])] <- med
}

write.csv(df, output, row.names = FALSE)
cat("Archivo guardado:", output, "\n")
