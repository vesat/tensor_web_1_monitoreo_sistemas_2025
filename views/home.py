import pymysql
import random
import pandas as pd
import dash
from dash import dcc, html, callback_context
from dash.dependencies import Input, Output, State, ALL
from dash import dash_table

import requests
from datetime import datetime as dat
import dash_bootstrap_components as dbc
import time
import json
import dash_daq as daq
from server import app
from dotenv import load_dotenv
import os



# Ruta base del proyecto
BASEDIR = os.path.dirname(os.path.abspath(__file__))
ENV_VARS = os.path.join(BASEDIR, ".env")
# se cargan las variables de entorno
load_dotenv(ENV_VARS)
########################
########################
host = os.environ.get('IP_API') #

port = os.environ.get('PORT_API')

############################################## URLS
url_equipos_habilitados = f"http://{host}:{port}/equipos_tensor?estado=1"
url_equipos_deshabilitados = f"http://{host}:{port}/equipos_tensor?estado=0"
url_descripcion = f"http://{host}:{port}/equipos_tensor?estado=1&descripcion=1"
url_log = f"http://{host}:{port}/log_servicios/ultimo/"


##################################################
colors = {
    'background': '#111111',
    'text': '#7FDBFF'
}
color_header = '#111111'
color_card1 = '#1c2833'
color_card2 = '#1c2833'
color_card3 = '#1c2833'
color_card4 = '#1c2833'
hora=dat.now()
##############3




def obtener_estado(id_tensor):
    url = f"http://{host}:{port}/log_servicios/ultimo/{id_tensor}"
    response = requests.get(url)
    salida_json = response.json()
    log = salida_json["estado_log"]
    equipo = salida_json["estado_equipo"]
    return log, equipo


def icono_por_estado(estado):
    if estado == False:
        return "🟢"
    elif estado == True:
        return "🔴"
    else:
        return "🟡"




layout = html.Div([dcc.Store(id='store-detalle'),
    dbc.Row([
            dbc.Col([dbc.Card([
            dbc.CardBody([
            dbc.Row([dbc.Col([html.H3('Monitoreo Equipos')])]),
                ###########################################################

                ###########################################################
                    dbc.Row([html.Div(id='tabla_monitoreo'),
                        dcc.Interval(id='interval_tabla_monitoreo', interval=30000, n_intervals=0),
                    ]),
                ######################################################################


        ])], color='#1c2833',
        style={"width": "86rem", 'border': 'black 2px solid', 'margin-left': '10px', 'text-align': 'center',
               'margin-top': '10px'}
        )], width=9),
    ########################################################################################3
    dbc.Col([html.Div(id='output-container'),

        ], width=3)


    ])


])



###############################################################
@app.callback(Output('tabla_monitoreo', 'children'),
    [Input('interval_tabla_monitoreo', 'n_intervals')])
def CARD_RESULT(id):
    print("#######$$$$$$$$$$$$$$$#############################")
    try:
        url = f"http://{host}:{port}/equipos_tensor?estado=1&descripcion=1"
        #################################3


        response = requests.get(url)
        salida_json = response.json()
        dataframe = pd.DataFrame(salida_json)


        return dbc.Table(
        # Encabezados de la tabla
        children=[
            html.Thead(html.Tr([html.Th(col) for col in dataframe.columns] + [html.Th("Action")]+ [html.Th("Log")]+ [html.Th("equipo")])),

            html.Tbody([
                html.Tr([
                    html.Td(dataframe.iloc[i][col]) for col in dataframe.columns ] + [
                    html.Td(dbc.Button("Detalle",
    id={'type': 'table-button', 'index': dataframe.iloc[i]["id_tensor"]},
    color="success",
    n_clicks=None
))   ,  html.Td(
                        icono_por_estado(
                            obtener_estado(dataframe.iloc[i]["id_tensor"])[0]
                        )
                    ),

                    # ========== NUEVO: consulta API para EQUIPO ========
                    html.Td(
                        icono_por_estado(
                            obtener_estado(dataframe.iloc[i]["id_tensor"])[1]
                        ))

                    ],style={"background-color": "lightgreen !important"}
                        )for i in range(len(dataframe))
            ])
        ],
        bordered=True,
        #dark=True,
        hover=True,
        responsive=True,
        striped=True,

    )

    except Exception as e:
        print(f"excepcion en result   es {e}")
        return ''


# Callback para manejar los clics en los botones de la tabla
@app.callback(
    Output('output-container', 'children'),
    [Input('store-detalle', 'data')]
)
def display_store(value):
    if value is None:
        return ""


    # Obtener ID del botón presionado

    else:

        #url = f"http://{host}:{port}/equipos_tensor?estado=1&descripcion=1"
        #################################3
        url = f"http://{host}:{port}/log_servicios/ultimo/{value}"
        #print(url)
        response = requests.get(url)
        salida_json = response.json()

        msj = salida_json['mensaje']
        dicc = json.loads(msj)
        id = dicc['id']
        ip = dicc['ip']
        fecha = dicc['ts']
        cpu = dicc['cpu']
        mem = dicc['mem']
        disk = dicc['disks']

        return dbc.Card([dbc.CardBody([dbc.Row([dbc.Col(['ID']),dbc.Col([id])]),
                                       dbc.Row([dbc.Col(['IP']),dbc.Col([ip])]),
                                       dbc.Row([dbc.Col(['FECHA']),dbc.Col([fecha])]),
                                       dbc.Row([dbc.Col(['CPU']),dbc.Col([cpu])]),
                                       dbc.Row([dbc.Col(['MEMORIA']),dbc.Col([mem])]),
                                       dbc.Row([dbc.Col(['DISC']),dbc.Col([disk[0]['used']])]),

        ])

                     ], color='#1c2833',
                    style={"width": "28rem", 'border': 'black 2px solid', 'margin-right': '5px', 'text-align': 'center',
                           'margin-top': '10px'}
                    )



@app.callback(
    Output('store-detalle', 'data'),
    Input({'type': 'table-button', 'index': ALL}, 'n_clicks'),
)
def store_click(n_clicks):
    ctx = dash.callback_context

    if not ctx.triggered:
        return dash.no_update

    triggered = ctx.triggered[0]
    value = triggered["value"]

    if value is None or value == 0:
        return dash.no_update

    button_id = json.loads(triggered['prop_id'].split('.')[0])
    return button_id['index']
