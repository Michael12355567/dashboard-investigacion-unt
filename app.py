from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title='Investigación UNT en cifras',page_icon='📊',layout='wide')
BASE=Path(__file__).resolve().parent/'data'
@st.cache_data
def load(name):
    return pd.read_csv(BASE/f'{name}.csv',dtype={'Código':'string'})
p=load('proyectos'); r=load('renacyt_anual'); f=load('renacyt_facultad'); l=load('laboratorios')
p['Facultad']=p['Facultad'].replace({'Ciencias Médicas':'Medicina'})
BLUE='#17466D'; GOLD='#C59A47'
st.markdown('''<style>.stApp{background:#f5f7fa;color:#182c43} [data-testid="stSidebar"]{background:#e9eff5} [data-testid="stMetric"]{background:white;padding:18px;border-radius:12px;border:1px solid #dce5ec} [data-testid="stMetricValue"]{color:#17466d} .hero{background:#173e60;color:white;padding:26px;border-radius:14px;margin-bottom:18px}.hero h1{color:white;margin:0;font-size:2rem}.hero p{color:#d8e5ef;margin:6px 0 0}</style><div class="hero"><small>UNIVERSIDAD NACIONAL DE TRUJILLO · UNIDAD DE ESTADÍSTICA</small><h1>Investigación UNT en cifras</h1><p>Observatorio de indicadores de investigación | Series y detalle institucional</p></div>''',unsafe_allow_html=True)
sections=['Vista general','Investigadores RENACYT','Proyectos de investigación','Laboratorios','Metodología y fuentes']
if 'section' not in st.session_state: st.session_state.section=sections[0]
page=st.sidebar.radio('Explorar indicadores',sections,key='section')
st.sidebar.caption('Fuentes: archivos Excel proporcionados. Los cortes varían según indicador.')
def go(s): st.session_state.section=s
def download(d,name): st.download_button('Descargar tabla CSV',d.to_csv(index=False).encode('utf-8-sig'),file_name=name+'.csv',mime='text/csv',key=name)
def bar(d,x,y,title,h=False):
    fig=px.bar(d,x=x,y=y,orientation='h' if h else 'v',text=x if h else y,title=title,color_discrete_sequence=[BLUE]);fig.update_traces(textposition='outside',cliponaxis=False);fig.update_layout(template='plotly_white',margin=dict(l=10,r=45,t=55,b=15),height=max(350,len(d)*32) if h else 350);st.plotly_chart(fig,use_container_width=True)
def annual(d): return d.groupby('Año').size().reindex(range(2021,2027),fill_value=0).rename('Proyectos').reset_index()
def table(d): st.dataframe(d,hide_index=True,use_container_width=True)
if page==sections[0]:
    st.subheader('Panorama institucional')
    a,b,c=st.columns(3);a.metric('RENACYT · 2026',int(r.iloc[-1]['Total acumulado']));b.metric('Proyectos · 2026',int((p['Año']==2026).sum()));c.metric('Laboratorios reportados',int(l['N.º de laboratorios'].sum()))
    a.caption('Corte: 10 de noviembre de 2026');b.caption('Consulta DIN: 19 de noviembre de 2026');c.caption('8 facultades · año no indicado')
    for col,s in zip([a,b,c],sections[1:4]):col.button('Explorar '+s, on_click=go,args=(s,),use_container_width=True)
    a,b=st.columns(2)
    with a: bar(annual(p),'Año','Proyectos','Proyectos por año')
    with b: bar(r,'Año','Total acumulado','Evolución histórica RENACYT')
    bar(l.sort_values('N.º de laboratorios'),'N.º de laboratorios','Facultad','Infraestructura de investigación reportada',True)
    st.info('Las cifras corresponden a indicadores diferentes: no deben sumarse entre sí ni acumularse los totales RENACYT de distintos años.')
elif page==sections[1]:
    st.subheader('Investigadores RENACYT')
    st.metric('Total acumulado 2026',340);st.caption('Corte: 10/11/2026')
    bar(r,'Año','Total acumulado','Evolución histórica 2019–2026')
    table(r);download(r,'renacyt_anual')
    st.subheader('Distribución por facultad y condición laboral · 2026')
    sel=st.multiselect('Facultad o grupo',f.iloc[:,0].tolist(),default=[]);q=f[f.iloc[:,0].isin(sel)] if sel else f
    st.metric('RENACYT en selección',int(q['Total RENACYT'].sum()))
    bar(q.sort_values('Total RENACYT'),'Total RENACYT','Facultad / grupo','Distribución 2026',True)
    m=q.melt(id_vars=['Facultad / grupo'],value_vars=list(f.columns[1:-1]),var_name='Condición',value_name='Investigadores'); st.plotly_chart(px.bar(m,x='Investigadores',y='Facultad / grupo',color='Condición',orientation='h',template='plotly_white',height=500),use_container_width=True)
    table(q);download(q,'renacyt_facultad');st.warning('Control de fuente: el detalle suma 306 docentes nombrados y 6 contratados, mientras el total original señala 304 y 7. Se conserva el detalle (total global 340); validar antes de publicar. Los externos no son una facultad.')
    st.caption('Los registros semestrales se conservan como fueron informados; no reconstruyen el total acumulado.')
elif page==sections[2]:
    st.subheader('Proyectos de investigación docente · DIN')
    a,b,c=st.columns(3);year=a.selectbox('Año',[2026,2025,2024,2023,2022,2021]);fac=b.multiselect('Facultad',sorted(p['Facultad'].unique()));search=c.text_input('Buscar título o código')
    subset=p[p['Facultad'].isin(fac)] if fac else p
    if search: subset=subset[subset['Título'].fillna('').str.contains(search,case=False,regex=False)|subset['Código'].fillna('').str.contains(search,case=False,regex=False)]
    q=subset[subset['Año']==year];a,b,c=st.columns(3);a.metric('Proyectos distintos',len(q));b.metric('Registros de participación',int(q['Registros de participación'].sum()));c.metric('Facultades con registros',q['Facultad'].nunique());st.caption('Los registros de participación no representan personas únicas de toda la universidad.')
    bar(annual(subset),'Año','Proyectos','Evolución anual de la selección de facultades y búsqueda')
    by=q.groupby('Facultad').size().rename('Proyectos').reset_index().sort_values('Proyectos');bar(by,'Proyectos','Facultad',f'Proyectos por facultad · {year}',True)
    st.subheader('Estado de los proyectos'); status=q['Proyecto'].fillna('Sin información').value_counts().rename_axis('Estado').reset_index(name='Proyectos');table(status)
    st.subheader('Detalle de proyectos');st.caption('Una fila por proyecto, no por integrante. Selecciona un proyecto para ver su ficha.')
    cols=['Facultad','Código','Título','Integrantes registrados','Proyecto','Ética inicial','Avance semestral','Informe','Ética final'];table(q[cols].sort_values(['Facultad','Título']));download(q,'proyectos_filtrados')
    if not q.empty:
        ix=st.selectbox('Seleccionar proyecto',q.index,format_func=lambda i:f"{q.loc[i,'Facultad']} | {q.loc[i,'Título']}")
        x=q.loc[ix];st.markdown('**'+str(x['Título'])+'**');st.write('Código:',x['Código'] if pd.notna(x['Código']) else 'No informado');st.write('Integrantes registrados:',x['Integrantes registrados']);st.write('Estado:',x['Proyecto'] if pd.notna(x['Proyecto']) else 'No informado');st.markdown(f"[Archivo fuente DIN]({x['Fuente']})")
elif page==sections[3]:
    st.subheader('Laboratorios de investigación');st.metric('Subtotal informado',int(l['N.º de laboratorios'].sum()));st.caption('8 facultades informadas; año no indicado en la fuente. Las facultades ausentes no equivalen a cero.')
    sel=st.multiselect('Facultad',l['Facultad'].tolist());q=l[l['Facultad'].isin(sel)] if sel else l;bar(q.sort_values('N.º de laboratorios'),'N.º de laboratorios','Facultad','Laboratorios por facultad',True);table(q);download(q,'laboratorios')
else:
    st.subheader('Metodología y fuentes');st.markdown('''**Proyectos:** identificados por año, facultad, archivo de origen y primera fila del proyecto. Esto conserva proyectos con códigos compartidos y proyectos sin código. Se contrastó la cantidad con la hoja Verificación. Los recuentos son anuales, no una estimación de proyectos únicos entre años. Los nombres de integrantes se excluyen del paquete público; solo se conservan conteos por proyecto.\n\n**RENACYT:** serie 2019–2026 y detalle por facultad y condición laboral de 2026. Corte 10/11/2026. Diferencia documentada en categorías laborales; validar antes de difusión oficial.\n\n**Laboratorios:** Tabla 28, ocho facultades, subtotal 84, sin fecha reportada.\n\n**Docentes investigadores UNT:** no se suministró un padrón institucional independiente; no se equipara a RENACYT ni a participantes de proyectos.\n\n**Fuentes:** renacyt y laboratoeios sde investigación (2).xlsx; UNT_Proyectos_Investigacion_Docente_2021_2026 (1) (2).xlsx, consulta del portal DIN 19/11/2026. Se homologó Ciencias Médicas a Medicina solo para presentación.''')
    table(annual(p))
st.divider();st.caption('UNT · Indicadores estadísticos de investigación | Prototipo basado en archivos proporcionados')
