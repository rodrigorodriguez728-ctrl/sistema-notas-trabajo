import streamlit as st

# 1. Base de datos (En el futuro esto puede ser un Excel o SQL)
alumnos = {
    "V-12345678": {
        "nombre": "Carlos Rodríguez",
        "resumen": [
            {"curso": "Excel Avanzado", "nota": "19/20"},
            {"curso": "Seguridad Industrial", "nota": "15/20"},
            {"curso": "Gestión de Proyectos", "nota": "18/20"}
        ]
    },
    "V-87654321": {
        "nombre": "Ana Morales",
        "resumen": [
            {"curso": "Excel Avanzado", "nota": "20/20"},
            {"curso": "Liderazgo", "nota": "17/20"}
        ]
    }
}

# 2. Configuración de la página web
st.set_page_config(page_title="Consulta de Cursos", page_icon="🎓")
st.title("Sistemas de Consulta Académica")
st.markdown("---")

# 3. Interfaz de usuario
cedula = st.text_input("Ingrese la Cédula del Alumno (ej: V-12345678):")

if st.button("Consultar Notas"):
    if cedula in alumnos:
        datos = alumnos[cedula]
        st.subheader(f"Alumno: {datos['nombre']}")
        
        # Mostramos los cursos en una tabla limpia
        st.table(datos['resumen'])
        
        st.success("Consulta realizada con éxito.")
    else:
        st.error("Cédula no encontrada en el sistema. Verifique e intente de nuevo.")

# Pie de página
st.sidebar.info("Panel Administrativo - Acceso Restringido")