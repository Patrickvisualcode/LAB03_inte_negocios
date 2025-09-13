frecuencia <- c(80, 50, 100, 26, 12)
sectores <- c("x1", "x2", "x3", "x4", "x5")

# Gráfico horizontal simple (base R)
png("grafico_sectores_horizontal.png", width=800, height=400)
barplot(frecuencia,
        names.arg = sectores,
        horiz = TRUE,
        las = 1,
        main = "Frecuencia por Sector",
        xlab = "Frecuencia")
dev.off()
print("Guardado: grafico_sectores_horizontal.png")
