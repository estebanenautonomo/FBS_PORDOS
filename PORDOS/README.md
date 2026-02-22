# Workflow de Módulos Concatenados

**Descripción:**
Este proyecto implementa un workflow de módulos concatenados donde cada módulo transforma un valor de entrada \( x \) en un valor de salida \( y \), dependiendo de un factor \( \alpha \). El workflow termina cuando se alcanza un escenario perdedor (cuando \( \alpha \leq \alpha_{\text{min}} \) o \( y \leq 0 \)) o cuando se llega al número máximo de concatenaciones \( N \). El resultado final es el beneficio neto \( z = y_{\text{último}} - x \).

---

## **Estructura del Proyecto**

/proyecto
├── /data
│   ├── parametros.csv       # Parámetros de entrada
│   └── resultados.csv       # Resultados generados
├── /src
│   ├── modelos.py           # Modelos Pydantic para validación
│   └── workflow.py          # Lógica del workflow
├── /tests
│   ├── conftest.py          # Fixtures para pytest
│   ├── test_modelos.py      # Pruebas para modelos Pydantic
│   └── test_workflow.py     # Pruebas para la lógica del workflow
├── README.md                # Documentación del proyecto
└── requirements.txt         # Dependencias del proyecto


---

## **Requisitos**

Para ejecutar este proyecto, necesitas tener instalado Python 3.10 o superior y las siguientes dependencias:

```bash
pip install pandas pydantic pytest


O instálalas desde el archivo requirements.txt

pip install -r requirements.txt


Ejemplos de Uso
Ejemplo 1: Escenario Ganador Parcial
Parámetros:

( x = 10000 )
( \alpha_{\text{min}} = 1.1 )
( N = 3 )
( \alpha = [1.2, 1.3, 0.9, 1.5] )
Resultado esperado:

El workflow terminará en la tercera iteración (escenario perdedor).
Beneficio neto ( z = 4040.0 ).

Ejemplo 2: Escenario Ganador Completo
Parámetros:

( x = 10000 )
( \alpha_{\text{min}} = 1.1 )
( N = 4 )
( \alpha = [1.2, 1.3, 1.5, 1.4] )
Resultado esperado:

El workflow completará las 4 iteraciones.
Beneficio neto ( z \approx 32760.0 ).

Ejemplo 3: Escenario Perdedor Inicial
Parámetros:

( x = 10000 )
( \alpha_{\text{min}} = 1.1 )
( N = 3 )
( \alpha = [0.9, 1.2, 1.3] )
Resultado esperado:

El workflow terminará en la primera iteración (escenario perdedor).
Beneficio neto ( z = -1000.0 ).

Personalización
1. Modificar Parámetros
Puedes modificar los parámetros en el archivo data/parametros.csv para probar diferentes escenarios.
2. Extender el Workflow
Si deseas extender la lógica del workflow, modifica el archivo src/workflow.py. Por ejemplo, puedes agregar reglas adicionales para calcular penalizaciones en escenarios perdedores.
3. Visualización de Resultados
Puedes usar un notebook de Jupyter para visualizar los resultados. Aquí tienes un ejemplo de cómo hacerlo:
python
Copiar

# /notebooks/analisis.ipynb
import pandas as pd
import matplotlib.pyplot as plt

# Cargar resultados
df = pd.read_csv("../data/resultados.csv")

# Graficar la evolución del valor
plt.plot(df["Iteración"], df["Valor Actual"], marker="o")
plt.xlabel("Iteración")
plt.ylabel("Valor Actual")
plt.title("Evolución del Valor por Iteración")
plt.grid()
plt.show()


Contribuciones
Si deseas contribuir a este proyecto, sigue estos pasos:

Haz un fork del repositorio.
Crea una rama con tu nueva funcionalidad: git checkout -b nueva-funcionalidad.
Haz commit de tus cambios: git commit -m "Agrega nueva funcionalidad".
Haz push a la rama: git push origin nueva-funcionalidad.
Abre un Pull Request.

Licencia
Este proyecto está bajo la licencia MIT. Consulta el archivo LICENSE para más detalles.
Copiar

---

### **Notas Adicionales**
- **Integración con Google Sheets:** Si deseas mantener la integración con Google Sheets, asegúrate de configurar las credenciales de la API de Google y actualizar el script `workflow.py` para leer/escribir directamente en la hoja de cálculo.
- **Documentación Adicional:** Si necesitas más detalles sobre la implementación, revisa los comentarios en el código fuente o los archivos de prueba.

Este `README.md` proporciona una guía clara para cualquier persona que quiera entender, ejecutar o contribuir a tu proyecto. ¿Necesitas ajustar algo o añadir más detalles?

