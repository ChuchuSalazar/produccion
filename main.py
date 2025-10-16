import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np


# Configuración de la página
st.set_page_config(page_title="Análisis Fundición y Colada", layout="wide", initial_sidebar_state="expanded")

# Título principal
st.title("📊 Análisis del Proceso de Fundición y Colada")
st.markdown("**Etapa FC - Análisis Descriptivo y de Valor Agregado**")
st.markdown("---")

# Definición de maestros
eventos_dict = {
    'EV-FC-01': 'Notificación de Despacho de Aluminio Primario',
    'EV-FC-02': 'Recepción de Aluminio Primario',
    'EV-FC-03': 'Colocación en Parrillas de Precalentamiento',
    'EV-FC-04': 'Carga de Horno Fusor',
    'EV-FC-05': 'Trasvase del Horno Fusor al Horno de Retención',
    'EV-FC-06': 'Proceso de Refinación y Filtrado',
    'EV-FC-07': 'Entrada del Aluminio Líquido a la Máquina de Colada',
    'EV-FC-08': 'Producción de Colada Continua'
}

# Datos de tiempos por actividad
tiempos_data = {
    'COD_ACTIVIDAD': [
        'AC-FC-01-01', 'AC-FC-01-02', 'AC-FC-02-01', 'AC-FC-02-02', 'AC-FC-02-03', 'AC-FC-02-04',
        'AC-FC-03-01', 'AC-FC-03-02', 'AC-FC-04-01', 'AC-FC-04-02', 'AC-FC-04-03', 'AC-FC-04-04',
        'AC-FC-04-05', 'AC-FC-04-06', 'AC-FC-04-07', 'AC-FC-04-08', 'AC-FC-04-09', 'AC-FC-04-10',
        'AC-FC-05-01', 'AC-FC-06-01', 'AC-FC-06-02', 'AC-FC-06-03', 'AC-FC-06-04', 'AC-FC-07-01',
        'AC-FC-07-02', 'AC-FC-07-03', 'AC-FC-07-04', 'AC-FC-07-05', 'AC-FC-07-06', 'AC-FC-07-07',
        'AC-FC-08-01', 'AC-FC-08-02', 'AC-FC-08-03', 'AC-FC-08-04', 'AC-FC-08-05'
    ],
    'COD_EVENTO': [
        'EV-FC-01', 'EV-FC-01', 'EV-FC-02', 'EV-FC-02', 'EV-FC-02', 'EV-FC-02',
        'EV-FC-03', 'EV-FC-03', 'EV-FC-04', 'EV-FC-04', 'EV-FC-04', 'EV-FC-04',
        'EV-FC-04', 'EV-FC-04', 'EV-FC-04', 'EV-FC-04', 'EV-FC-04', 'EV-FC-04',
        'EV-FC-05', 'EV-FC-06', 'EV-FC-06', 'EV-FC-06', 'EV-FC-06', 'EV-FC-07',
        'EV-FC-07', 'EV-FC-07', 'EV-FC-07', 'EV-FC-07', 'EV-FC-07', 'EV-FC-07',
        'EV-FC-08', 'EV-FC-08', 'EV-FC-08', 'EV-FC-08', 'EV-FC-08'
    ],
    'TIEMPO_ESTIMADO_HORAS': [
        1, 96, 0.5, 0.5, 0.67, 0.33, 0.5, 6, 0.5, 2.5, 0.25, 0.08,
        0.25, 0.25, 0.5, 2.5, 0.25, 0.33, 0.25, 0.25, 0.08, 0.5, 0.08, 0.42,
        0.03, 0.05, 0.17, 0.08, 1.5, 4.55, 0.25, 0.42, 0.75, 0.25, 0.42
    ]
}

# Datos de recursos
recursos_data = {
    'EP': ['FC'] * 92,
    'EV': [1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 8, 8, 8, 8, 8, 8, 8, 8],
    'AC': [1, 2, 2, 2, 1, 2, 2, 2, 3, 3, 4, 1, 1, 1, 1, 1, 2, 1, 1, 1, 2, 2, 3, 3, 3, 3, 4, 5, 5, 6, 6, 7, 7, 7, 7, 7, 7, 7, 8, 8, 8, 9, 9, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 1, 2, 2, 3, 4, 4, 5, 5, 6, 7, 7, 7, 7, 7, 7, 1, 1, 1, 2, 2, 3, 3, 4],
    'INSUMO': ['MO-GE', 'MO-SP', 'SU-EL', 'SU-GN', 'MO-DP', 'MO-OR', 'RM-BL', 'MO-OM', 'RM-MC', 'MO-OR', 'RM-BL', 'IN-AL', 'MO-OH', 'MO-OM', 'RM-MC', 'SU-GN', 'MO-TH', 'MO-OM', 'RM-MC', 'SU-GN', 'MO-TH', 'SU-GN', 'MO-OH', 'MO-OM', 'RM-MC', 'SU-CR', 'MO-OH', 'MO-LB', 'RM-EF', 'MO-OH', 'MO-TH', 'IN-FE', 'IN-SF', 'IN-SI', 'MO-OH', 'MO-OM', 'RM-MC', 'RM-MC', 'MO-OH', 'MO-OM', 'RM-MC', 'MO-OH', 'MO-OM', 'MO-AY', 'MO-AY', 'MO-OH', 'MO-TH', 'SU-CR', 'SU-CT', 'SU-GN', 'SU-TP', 'IN-SF', 'MO-OH', 'MO-OM', 'MO-TH', 'MO-OP', 'MO-SP', 'MO-AY', 'MO-AH', 'MO-AH', 'MO-AY', 'MO-OM', 'MO-OP', 'MO-OP', 'RM-MC', 'SU-CR', 'SU-CT', 'SU-LS', 'IN-TB', 'MO-OP', 'MO-AY', 'MO-AY', 'MO-OP', 'MO-AY', 'MO-OP', 'MO-OP', 'SU-AR', 'MO-OP', 'MO-AY', 'MO-OP', 'RM-PA', 'SU-AR', 'SU-CR', 'SU-GC', 'MO-AS', 'MO-AY', 'MO-OP', 'MO-SP', 'MO-AY', 'MO-AY', 'MO-AY', 'MO-OP']
}

# Crear DataFrames
df_tiempos = pd.DataFrame(tiempos_data)
df_recursos = pd.DataFrame(recursos_data)

# Agregar descripción de eventos
df_tiempos['EVENTO_DESC'] = df_tiempos['COD_EVENTO'].map(eventos_dict)

# Calcular métricas por evento
df_metricas_evento = df_tiempos.groupby(['COD_EVENTO', 'EVENTO_DESC']).agg({
    'TIEMPO_ESTIMADO_HORAS': 'sum',
    'COD_ACTIVIDAD': 'count'
}).reset_index()
df_metricas_evento.columns = ['COD_EVENTO', 'EVENTO_DESC', 'TIEMPO_TOTAL', 'NUM_ACTIVIDADES']

# Calcular tiempo total del proceso
tiempo_total_proceso = df_metricas_evento['TIEMPO_TOTAL'].sum()
df_metricas_evento['PORCENTAJE_TIEMPO'] = (df_metricas_evento['TIEMPO_TOTAL'] / tiempo_total_proceso * 100).round(2)

# Calcular tiempo acumulado
df_metricas_evento = df_metricas_evento.sort_values('COD_EVENTO')
df_metricas_evento['TIEMPO_ACUMULADO'] = df_metricas_evento['TIEMPO_TOTAL'].cumsum()

# Contar recursos por evento
df_recursos['COD_EVENTO'] = 'EV-FC-' + df_recursos['EV'].astype(str).str.zfill(2)
df_recursos['TIPO_RECURSO'] = df_recursos['INSUMO'].str[:2]

recursos_por_evento = df_recursos.groupby(['COD_EVENTO', 'TIPO_RECURSO']).size().reset_index(name='CANTIDAD')
recursos_pivot = recursos_por_evento.pivot(index='COD_EVENTO', columns='TIPO_RECURSO', values='CANTIDAD').fillna(0).reset_index()

# Merge con métricas de evento
df_completo = df_metricas_evento.merge(recursos_pivot, on='COD_EVENTO', how='left')
df_completo = df_completo.fillna(0)

# Calcular total de recursos por evento
columnas_recursos = [col for col in df_completo.columns if col in ['MO', 'RM', 'IN', 'SU']]
df_completo['TOTAL_RECURSOS'] = df_completo[columnas_recursos].sum(axis=1)

# Calcular índice de valor agregado
total_recursos_proceso = df_completo['TOTAL_RECURSOS'].sum()
df_completo['PCT_RECURSOS'] = (df_completo['TOTAL_RECURSOS'] / total_recursos_proceso * 100).round(2)
df_completo['INDICE_VA'] = (df_completo['PORCENTAJE_TIEMPO'] / df_completo['PCT_RECURSOS']).round(2)
df_completo['CLASIFICACION_VA'] = df_completo['INDICE_VA'].apply(
    lambda x: 'Alto Valor' if x > 1.2 else ('Valor Medio' if x > 0.8 else 'Optimizable')
)

# Parámetros de producción
st.sidebar.header("⚙️ Parámetros de Producción")
productividad = st.sidebar.number_input("Productividad (TN/h)", value=1.53, format="%.2f")
peso_bobina = st.sidebar.number_input("Peso Bobina (Kg)", value=7000)
velocidad = st.sidebar.number_input("Velocidad (m/min)", value=1.15, format="%.2f")
dimensiones = st.sidebar.text_input("Dimensiones", value="6 x 1370 mm")

# KPIs principales
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("⏱️ Tiempo Total", f"{tiempo_total_proceso:.1f} h")
    
with col2:
    st.metric("📋 Total Eventos", len(eventos_dict))
    
with col3:
    st.metric("✅ Actividades", len(df_tiempos))
    
with col4:
    toneladas_producidas = tiempo_total_proceso * productividad
    st.metric("🏭 Producción Estimada", f"{toneladas_producidas:.1f} TN")

st.markdown("---")

# Tabs para diferentes vistas
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Vista General", 
    "⏰ Análisis de Tiempos", 
    "🔧 Recursos", 
    "💎 Valor Agregado",
    "🌞 Sunburst"
])

with tab1:
    st.header("Vista General del Proceso")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Gráfico de barras - Tiempo por evento
        fig_barras = px.bar(
            df_metricas_evento,
            x='EVENTO_DESC',
            y='TIEMPO_TOTAL',
            title='Distribución de Tiempo por Evento',
            labels={'TIEMPO_TOTAL': 'Tiempo (horas)', 'EVENTO_DESC': 'Evento'},
            color='TIEMPO_TOTAL',
            color_continuous_scale='Blues'
        )
        fig_barras.update_xaxes(tickangle=-45)
        st.plotly_chart(fig_barras, use_container_width=True)
    
    with col2:
        # Gráfico de pastel - Porcentaje de tiempo
        fig_pie = px.pie(
            df_metricas_evento,
            values='PORCENTAJE_TIEMPO',
            names='EVENTO_DESC',
            title='Porcentaje de Tiempo por Evento',
            hole=0.4
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    # Tabla resumen
    st.subheader("Resumen de Eventos")
    st.dataframe(
        df_metricas_evento[['EVENTO_DESC', 'TIEMPO_TOTAL', 'PORCENTAJE_TIEMPO', 'NUM_ACTIVIDADES']].style.format({
            'TIEMPO_TOTAL': '{:.2f} h',
            'PORCENTAJE_TIEMPO': '{:.1f}%',
            'NUM_ACTIVIDADES': '{:.0f}'
        }),
        use_container_width=True
    )

with tab2:
    st.header("Análisis de Tiempos")
    
    # Línea de tiempo acumulada
    fig_timeline = go.Figure()
    fig_timeline.add_trace(go.Scatter(
        x=df_metricas_evento['EVENTO_DESC'],
        y=df_metricas_evento['TIEMPO_ACUMULADO'],
        mode='lines+markers',
        name='Tiempo Acumulado',
        fill='tozeroy',
        line=dict(color='#8B5CF6', width=3),
        marker=dict(size=10)
    ))
    fig_timeline.update_layout(
        title='Línea de Tiempo del Proceso (Acumulado)',
        xaxis_title='Evento',
        yaxis_title='Tiempo Acumulado (horas)',
        hovermode='x unified'
    )
    fig_timeline.update_xaxes(tickangle=-45)
    st.plotly_chart(fig_timeline, use_container_width=True)
    
    # Comparación de tiempos
    col1, col2 = st.columns(2)
    
    with col1:
        # Top 5 eventos más largos
        top_eventos = df_metricas_evento.nlargest(5, 'TIEMPO_TOTAL')
        fig_top = px.bar(
            top_eventos,
            x='TIEMPO_TOTAL',
            y='EVENTO_DESC',
            orientation='h',
            title='Top 5 Eventos por Duración',
            color='TIEMPO_TOTAL',
            color_continuous_scale='Reds'
        )
        st.plotly_chart(fig_top, use_container_width=True)
    
    with col2:
        # Distribución de actividades
        fig_act = px.bar(
            df_metricas_evento,
            x='EVENTO_DESC',
            y='NUM_ACTIVIDADES',
            title='Número de Actividades por Evento',
            color='NUM_ACTIVIDADES',
            color_continuous_scale='Greens'
        )
        fig_act.update_xaxes(tickangle=-45)
        st.plotly_chart(fig_act, use_container_width=True)
    
    # Detalle de tiempos por actividad
    st.subheader("Detalle de Actividades")
    df_detalle = df_tiempos.merge(
        df_metricas_evento[['COD_EVENTO', 'TIEMPO_TOTAL']], 
        on='COD_EVENTO'
    )
    df_detalle['PCT_DEL_EVENTO'] = (df_detalle['TIEMPO_ESTIMADO_HORAS'] / df_detalle['TIEMPO_TOTAL'] * 100).round(2)
    
    st.dataframe(
        df_detalle[['COD_ACTIVIDAD', 'EVENTO_DESC', 'TIEMPO_ESTIMADO_HORAS', 'PCT_DEL_EVENTO']].style.format({
            'TIEMPO_ESTIMADO_HORAS': '{:.2f} h',
            'PCT_DEL_EVENTO': '{:.1f}%'
        }),
        use_container_width=True
    )

with tab3:
    st.header("Análisis de Recursos")
    
    # Gráfico de barras apiladas por tipo de recurso
    fig_recursos = go.Figure()
    
    colores_recursos = {
        'MO': '#3B82F6',  # Azul
        'RM': '#10B981',  # Verde
        'IN': '#F59E0B',  # Amarillo
        'SU': '#EF4444'   # Rojo
    }
    
    for recurso in ['MO', 'RM', 'IN', 'SU']:
        if recurso in df_completo.columns:
            fig_recursos.add_trace(go.Bar(
                name=f'{recurso} - {"Mano de Obra" if recurso=="MO" else "Rec. Materiales" if recurso=="RM" else "Insumos" if recurso=="IN" else "Suministros"}',
                x=df_completo['EVENTO_DESC'],
                y=df_completo[recurso],
                marker_color=colores_recursos.get(recurso, '#999999')
            ))
    
    fig_recursos.update_layout(
        title='Recursos Utilizados por Evento (Apilado)',
        barmode='stack',
        xaxis_title='Evento',
        yaxis_title='Cantidad de Recursos',
        hovermode='x unified'
    )
    fig_recursos.update_xaxes(tickangle=-45)
    st.plotly_chart(fig_recursos, use_container_width=True)
    
    # Resumen por tipo de recurso
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Resumen por Tipo de Recurso")
        resumen_recursos = {}
        for recurso in ['MO', 'RM', 'IN', 'SU']:
            if recurso in df_completo.columns:
                resumen_recursos[recurso] = df_completo[recurso].sum()
        
        df_resumen_rec = pd.DataFrame(list(resumen_recursos.items()), columns=['Tipo', 'Total'])
        df_resumen_rec['Descripción'] = df_resumen_rec['Tipo'].map({
            'MO': 'Mano de Obra',
            'RM': 'Recursos Materiales',
            'IN': 'Insumos',
            'SU': 'Suministros'
        })
        
        fig_pie_rec = px.pie(
            df_resumen_rec,
            values='Total',
            names='Descripción',
            title='Distribución Total de Recursos',
            color_discrete_sequence=['#3B82F6', '#10B981', '#F59E0B', '#EF4444']
        )
        st.plotly_chart(fig_pie_rec, use_container_width=True)
    
    with col2:
        st.subheader("Top 5 Eventos por Consumo de Recursos")
        top_recursos = df_completo.nlargest(5, 'TOTAL_RECURSOS')[['EVENTO_DESC', 'TOTAL_RECURSOS', 'MO', 'RM', 'IN', 'SU']]
        st.dataframe(
            top_recursos.style.format({
                'TOTAL_RECURSOS': '{:.0f}',
                'MO': '{:.0f}',
                'RM': '{:.0f}',
                'IN': '{:.0f}',
                'SU': '{:.0f}'
            }),
            use_container_width=True
        )
    
    # Detalle completo de recursos
    st.subheader("Detalle de Recursos por Evento")
    st.dataframe(
        df_completo[['EVENTO_DESC', 'MO', 'RM', 'IN', 'SU', 'TOTAL_RECURSOS']].style.format({
            'MO': '{:.0f}',
            'RM': '{:.0f}',
            'IN': '{:.0f}',
            'SU': '{:.0f}',
            'TOTAL_RECURSOS': '{:.0f}'
        }),
        use_container_width=True
    )

with tab4:
    st.header("Análisis de Valor Agregado")
    
    # Gráfico dual: Tiempo vs Recursos
    fig_dual = make_subplots(specs=[[{"secondary_y": True}]])
    
    fig_dual.add_trace(
        go.Bar(
            name='Tiempo (h)',
            x=df_completo['EVENTO_DESC'],
            y=df_completo['TIEMPO_TOTAL'],
            marker_color='#3B82F6'
        ),
        secondary_y=False
    )
    
    fig_dual.add_trace(
        go.Scatter(
            name='Total Recursos',
            x=df_completo['EVENTO_DESC'],
            y=df_completo['TOTAL_RECURSOS'],
            mode='lines+markers',
            marker=dict(size=10, color='#10B981'),
            line=dict(width=3, color='#10B981')
        ),
        secondary_y=True
    )
    
    fig_dual.update_layout(
        title='Relación Tiempo vs Recursos por Evento',
        hovermode='x unified'
    )
    fig_dual.update_xaxes(title_text="Evento", tickangle=-45)
    fig_dual.update_yaxes(title_text="Tiempo (horas)", secondary_y=False)
    fig_dual.update_yaxes(title_text="Total Recursos", secondary_y=True)
    
    st.plotly_chart(fig_dual, use_container_width=True)
    
    # Tabla de índice de valor agregado
    st.subheader("Índice de Valor Agregado por Evento")
    st.info("""
    **Índice de Valor Agregado (VA)** = (% Tiempo del Proceso) / (% Recursos del Proceso)
    
    - **> 1.2**: Alto Valor - El evento genera más valor relativo a los recursos consumidos
    - **0.8 - 1.2**: Valor Medio - Balance razonable entre tiempo y recursos
    - **< 0.8**: Optimizable - Consumo elevado de recursos relativo al tiempo
    """)
    
    # Función para colorear filas según clasificación
    
    def color_clasificacion(row):
        if row['Clasificación'] == 'Alto Valor':
            return ['background-color: #D1FAE5'] * len(row)
        elif row['Clasificación'] == 'Valor Medio':
            return ['background-color: #FEF3C7'] * len(row)
        else:
            return ['background-color: #FEE2E2'] * len(row)

    
    df_va_display = df_completo[['EVENTO_DESC', 'PORCENTAJE_TIEMPO', 'PCT_RECURSOS', 'INDICE_VA', 'CLASIFICACION_VA']].copy()
    df_va_display.columns = ['Evento', '% Tiempo', '% Recursos', 'Índice VA', 'Clasificación']
    
    st.dataframe(
        df_va_display.style.apply(color_clasificacion, axis=1).format({
            '% Tiempo': '{:.1f}%',
            '% Recursos': '{:.1f}%',
            'Índice VA': '{:.2f}'
        }),
        use_container_width=True
    )
    
    # Gráfico de índice VA
    col1, col2 = st.columns(2)
    
    with col1:
        fig_indice = px.bar(
            df_completo,
            x='EVENTO_DESC',
            y='INDICE_VA',
            title='Índice de Valor Agregado por Evento',
            color='CLASIFICACION_VA',
            color_discrete_map={
                'Alto Valor': '#10B981',
                'Valor Medio': '#F59E0B',
                'Optimizable': '#EF4444'
            }
        )
        fig_indice.add_hline(y=1.2, line_dash="dash", line_color="green", annotation_text="Alto Valor")
        fig_indice.add_hline(y=0.8, line_dash="dash", line_color="red", annotation_text="Optimizable")
        fig_indice.update_xaxes(tickangle=-45)
        st.plotly_chart(fig_indice, use_container_width=True)
    
    with col2:
        # Conteo de eventos por clasificación
        clasificacion_count = df_completo['CLASIFICACION_VA'].value_counts().reset_index()
        clasificacion_count.columns = ['Clasificación', 'Cantidad']
        
        fig_class = px.pie(
            clasificacion_count,
            values='Cantidad',
            names='Clasificación',
            title='Distribución de Eventos por Clasificación VA',
            color='Clasificación',
            color_discrete_map={
                'Alto Valor': '#10B981',
                'Valor Medio': '#F59E0B',
                'Optimizable': '#EF4444'
            }
        )
        st.plotly_chart(fig_class, use_container_width=True)
    
    # Recomendaciones
    st.subheader("🎯 Recomendaciones de Optimización")
    
    eventos_optimizar = df_completo[df_completo['CLASIFICACION_VA'] == 'Optimizable']
    evento_critico = df_completo.loc[df_completo['PORCENTAJE_TIEMPO'].idxmax()]
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.warning(f"""
        **Eventos a Optimizar:** {len(eventos_optimizar)}
        
        Requieren revisión de eficiencia de recursos
        """)
    
    with col2:
        st.info(f"""
        **Evento Crítico:**
        
        {evento_critico['EVENTO_DESC'][:30]}...
        
        Representa {evento_critico['PORCENTAJE_TIEMPO']:.1f}% del tiempo total
        """)
    
    with col3:
        st.success(f"""
        **Próxima Fase:**
        
        Cuantificación de costos por recurso para estructura de costos completa
        """)

with tab5:
    st.header("Diagrama Sunburst - Jerarquía del Proceso")
    
    # Preparar datos para sunburst de forma más simple
    labels = []
    parents = []
    values = []
    texts = []
    
    # Nivel 1: Raíz
    labels.append('Proceso FC')
    parents.append('')
    values.append(tiempo_total_proceso)
    texts.append(f'{tiempo_total_proceso:.1f}h')
    
    # Nivel 2: Eventos (usando código corto)
    for idx, row in df_metricas_evento.iterrows():
        event_label = f"Evento {row['COD_EVENTO'][-2:]}"
        labels.append(event_label)
        parents.append('Proceso FC')
        values.append(row['TIEMPO_TOTAL'])
        texts.append(f"{row['TIEMPO_TOTAL']:.1f}h - {row['EVENTO_DESC'][:30]}")
    
    # Nivel 3: Actividades
    for idx, row in df_tiempos.iterrows():
        event_label = f"Evento {row['COD_EVENTO'][-2:]}"
        labels.append(row['COD_ACTIVIDAD'])
        parents.append(event_label)
        values.append(row['TIEMPO_ESTIMADO_HORAS'])
        texts.append(f"{row['TIEMPO_ESTIMADO_HORAS']:.2f}h")
    
    # Crear DataFrame
    df_sunburst = pd.DataFrame({
        'labels': labels,
        'parents': parents,
        'values': values,
        'text': texts
    })
    
    # Crear gráfico sunburst
    fig_sunburst = go.Figure(go.Sunburst(
        labels=df_sunburst['labels'],
        parents=df_sunburst['parents'],
        values=df_sunburst['values'],
        text=df_sunburst['text'],
        branchvalues="total",
        marker=dict(
            colors=df_sunburst['values'],
            colorscale='Blues',
            line=dict(width=2, color='white')
        ),
        hovertemplate='<b>%{label}</b><br>%{text}<br><extra></extra>',
    ))
    
    fig_sunburst.update_layout(
        title='Jerarquía del Proceso: FC → Eventos → Actividades',
        height=700,
        margin=dict(t=50, l=0, r=0, b=0)
    )
    
    st.plotly_chart(fig_sunburst, use_container_width=True)
    
    st.info("""
    **Interpretación del Sunburst:**
    - **Centro**: Proceso completo de Fundición y Colada (FC)
    - **Anillo Medio**: Los 8 eventos del proceso (EV01 - EV08)
    - **Anillo Exterior**: Actividades individuales de cada evento
    - **Tamaño**: Proporcional al tiempo estimado en horas
    - **Color**: Gradiente según tiempo (azul más oscuro = mayor tiempo)
    
    💡 **Interacción**: Haga clic en cualquier segmento para hacer zoom
    """)
    
    # Tabla resumen con columnas correctas
    st.subheader("📋 Resumen de Eventos")
    
    # Preparar dataframe para mostrar
    df_tabla_sunburst = df_metricas_evento[['EVENTO_DESC', 'COD_EVENTO', 'TIEMPO_TOTAL', 'PORCENTAJE_TIEMPO']].copy()
    df_tabla_sunburst.columns = ['EVENTO', 'PROCESO', 'TIEMPO (HRS)', '%']
    
    # Formatear y mostrar
    st.dataframe(
        df_tabla_sunburst.style.format({
            'TIEMPO (HRS)': '{:.2f}',
            '%': '{:.1f}%'
        }).background_gradient(subset=['TIEMPO (HRS)'], cmap='Blues'),
        use_container_width=True,
        hide_index=True
    )
    
    # Estadísticas del sunburst
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("📊 Niveles Jerárquicos", "3", help="Proceso → Evento → Actividad")
    
    with col2:
        st.metric("🎯 Total Eventos", len(eventos_dict))
    
    with col3:
        st.metric("✅ Total Actividades", len(df_tiempos))
    
    with col4:
        st.metric("⏱️ Tiempo Total", f"{tiempo_total_proceso:.1f} h")
    
    # Análisis adicional por evento
    st.subheader("📊 Análisis Detallado por Evento")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Evento con más actividades
        evento_mas_actividades = df_metricas_evento.loc[df_metricas_evento['NUM_ACTIVIDADES'].idxmax()]
        st.info(f"""
        **🔝 Evento con más actividades:**
        
        {evento_mas_actividades['EVENTO_DESC']}
        
        **Actividades:** {int(evento_mas_actividades['NUM_ACTIVIDADES'])}  
        **Tiempo:** {evento_mas_actividades['TIEMPO_TOTAL']:.1f} h
        """)
    
    with col2:
        # Evento con más tiempo
        evento_mas_tiempo = df_metricas_evento.loc[df_metricas_evento['TIEMPO_TOTAL'].idxmax()]
        st.warning(f"""
        **⏰ Evento con mayor duración:**
        
        {evento_mas_tiempo['EVENTO_DESC']}
        
        **Tiempo:** {evento_mas_tiempo['TIEMPO_TOTAL']:.1f} h  
        **Porcentaje:** {evento_mas_tiempo['PORCENTAJE_TIEMPO']:.1f}%
        """)
    
    # Tabla detallada de actividades por evento
    st.subheader("🔍 Detalle de Actividades por Evento")
    
    evento_seleccionado = st.selectbox(
        "Seleccione un evento para ver sus actividades:",
        options=df_metricas_evento['EVENTO_DESC'].tolist(),
        index=0
    )
    
    # Filtrar actividades del evento seleccionado
    codigo_evento = df_metricas_evento[df_metricas_evento['EVENTO_DESC'] == evento_seleccionado]['COD_EVENTO'].values[0]
    df_actividades_evento = df_tiempos[df_tiempos['COD_EVENTO'] == codigo_evento].copy()
    
    # Calcular porcentaje dentro del evento
    tiempo_evento = df_actividades_evento['TIEMPO_ESTIMADO_HORAS'].sum()
    df_actividades_evento['PCT_EVENTO'] = (df_actividades_evento['TIEMPO_ESTIMADO_HORAS'] / tiempo_evento * 100).round(2)
    
    # Preparar tabla de actividades
    df_actividades_display = df_actividades_evento[['COD_ACTIVIDAD', 'TIEMPO_ESTIMADO_HORAS', 'PCT_EVENTO']].copy()
    df_actividades_display.columns = ['ACTIVIDAD', 'TIEMPO (HRS)', '% DEL EVENTO']
    
    st.dataframe(
        df_actividades_display.style.format({
            'TIEMPO (HRS)': '{:.2f}',
            '% DEL EVENTO': '{:.1f}%'
        }).background_gradient(subset=['TIEMPO (HRS)'], cmap='YlOrRd'),
        use_container_width=True,
        hide_index=True
    )
    
    # Métricas del evento seleccionado
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("⏱️ Tiempo Total", f"{tiempo_evento:.2f} h")
    
    with col2:
        st.metric("📝 Actividades", len(df_actividades_evento))
    
    with col3:
        tiempo_promedio = tiempo_evento / len(df_actividades_evento)
        st.metric("⌀ Tiempo Promedio", f"{tiempo_promedio:.2f} h")


# Sección de exportación de datos
st.markdown("---")
st.header("📥 Exportación de Datos")

col1, col2, col3 = st.columns(3)

with col1:
    # Exportar métricas de eventos
    csv_eventos = df_completo.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📊 Descargar Métricas de Eventos (CSV)",
        data=csv_eventos,
        file_name="metricas_eventos_fc.csv",
        mime="text/csv"
    )
with col2:
    # Exportar detalle de actividades
    csv_actividades = df_tiempos.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="⏱️ Descargar Tiempos de Actividades (CSV)",
        data=csv_actividades,
        file_name="tiempos_actividades_fc.csv",
        mime="text/csv"
    )

with col3:
    # Exportar recursos
    csv_recursos = df_recursos.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="🔧 Descargar Detalle de Recursos (CSV)",
        data=csv_recursos,
        file_name="recursos_fc.csv",
        mime="text/csv"
    )

    # Footer con información adicional
    st.markdown("---")
    st.subheader("📋 Información del Proceso")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **Parámetros de Producción:**
        - Producto: Bobina de 7000 Kg
        - Dimensiones: 6 x 1370 mm
        - Productividad: 1.53 TN/h
        - Velocidad: 1.15 m/min
        """)
    
    with col2:
        st.markdown(f"""
        **Métricas Calculadas:**
        - Tiempo Total del Proceso: {tiempo_total_proceso:.1f} horas
        - Producción Estimada: {tiempo_total_proceso * productividad:.1f} TN
        - Número de Bobinas: {(tiempo_total_proceso * productividad * 1000 / peso_bobina):.1f}
        - Tiempo Promedio por Evento: {tiempo_total_proceso / 8:.1f} horas
        """)

st.markdown("---")
st.markdown("""
### 🎯 Próximas Fases del Análisis

1. **Fase Actual (Completada)**: Análisis Descriptivo del Proceso de Fundición y Colada
   - ✅ Identificación de eventos y actividades
   - ✅ Cuantificación de tiempos
   - ✅ Análisis de recursos consumidos
   - ✅ Cálculo de valor agregado

2. **Próxima Fase**: Cuantificación de Costos
   - 💰 Asignación de costos por tipo de recurso (MO, RM, IN, SU)
   - 💰 Cálculo de costo por actividad
   - 💰 Costo por evento
   - 💰 Estructura de costos del proceso FC

3. **Fases Siguientes**: 
   - Análisis de las etapas: LG (Laminación Gruesa), LF (Laminación Fina), AE (Acabado y Empaque)
   - Integración de la cadena de valor completa
   - Estructura de costos total verificable
   - Identificación de oportunidades de optimización

### 📊 Tipos de Recursos Considerados

| Código | Descripción | Ejemplos |
|--------|-------------|----------|
| **MO** | Mano de Obra | GE (Gerente), SP (Supervisor), OP (Operador), OH (Operador de Horno), etc. |
| **RM** | Recursos Materiales | MC (Montacargas), GR (Grúa), BL (Balanza), EF (Espectrofotómetro), etc. |
| **IN** | Insumos | AL (Aluminio Primario), FE (Hierro), SI (Silicio), TB (Titanio Boro), etc. |
| **SU** | Suministros | EL (Electricidad), GN (Gas Natural), CR (Combustible), etc. |

""")

# Información de contacto o notas
st.sidebar.markdown("---")
st.sidebar.markdown("""
### 📌 Notas Importantes

Este análisis es la **Fase 1** del proyecto de costeo del proceso productivo.

Los datos presentados son estimaciones basadas en los tiempos estándar del proceso.

Para cuantificación de costos reales, será necesario incorporar:
- Tarifas horarias de personal
- Costos de operación de equipos
- Precios de insumos
- Costos de suministros

**Versión:** 1.0  
**Etapa:** Fundición y Colada (FC)
""")

st.sidebar.success("✅ Análisis descriptivo completado. Listo para fase de costeo.")

# Footer usando HTML component
footer_component = """
<div style="background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 50%, #06b6d4 100%); padding: 40px 20px; border-radius: 15px; box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2); color: white; text-align: center; margin-top: 30px;">
    <h2 style="margin: 0 0 20px 0; font-size: 20px; letter-spacing: 2px;">Desarrollado por:</h2>
    <div style="border-top: 2px solid rgba(255,255,255,0.3); border-bottom: 2px solid rgba(255,255,255,0.3); padding: 20px; margin: 20px auto; max-width: 600px;">
        <h3 style="margin: 0 0 10px 0; font-size: 20px;">MSc. Jesús Fernando Salazar R.</h3>
        <p style="margin: 5px 0;">📱 +58 414 286 8869</p>
        <p style="margin: 5px 0;">📧 auditoria.Vzla@gmail.com</p>
        <p style="margin-top: 10px; font-size: 13px; opacity: 0.9;">Consultor</p>
    </div>
    <p style="font-size: 20px; font-weight: bold; margin: 20px 0;">Transformando Datos en Decisiones Estratégicas</p>
    <div style="margin-top: 20px;">
        <span style="background: rgba(255,255,255,0.2); padding: 8px 15px; border-radius: 20px; margin: 5px; display: inline-block; font-size: 12px;">📊 Analytics</span>
        <span style="background: rgba(255,255,255,0.2); padding: 8px 15px; border-radius: 20px; margin: 5px; display: inline-block; font-size: 12px;">🤖 AI/ML</span>
        <span style="background: rgba(255,255,255,0.2); padding: 8px 15px; border-radius: 20px; margin: 5px; display: inline-block; font-size: 12px;">⚙️ Industry 4.0</span>
    </div>
    <p style="margin-top: 20px; font-size: 11px; opacity: 0.8;">Sistema de Análisis de Costos v1.0 | © 2025 - Todos los derechos reservados</p>
</div>
"""

components.html(footer_component, height=400)