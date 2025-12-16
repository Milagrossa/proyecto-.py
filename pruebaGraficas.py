"""
import matplotlib.pyplot as plt

meses = ["ENE", "FEB", "MAR", "ABR"]
ventas = [120, 150, 90, 200]

plt.figure (fitsize = (7,4))
plt.plot(meses, ventas, marker = "o")
plt.title("Ventas por mes")
plt.xlabel("Mes")
plt.ylabel("Ventas")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

"""
"""
import pandas as pd
import plotly.express as px

df = pd.DataFrame({
    "Mes": ["Ene", "Feb", "Mar", "Abr"],
    "Ventas": [120, 150, 90, 200]
})

fig = px.line(df, x="Mes", y="Ventas", markers=True, title="Ventas por mes")
fig.update_layout(template="plotly_white")  # look más tipo Excel
fig.show()
"""