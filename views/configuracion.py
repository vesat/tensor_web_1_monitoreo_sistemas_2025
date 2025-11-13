import pymysql
import random
import pandas as pd
import dash
from dash import dcc
from dash import html
from dash import dash_table
from dash.dependencies import Input, Output, State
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
url_cambio_estado = f"http://{host}:{port}/equipos_tensor/cambiar_estado"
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



layout = html.Div([
    dbc.Row([
        dbc.Col([dbc.Card([
            dbc.CardBody([
                dbc.Row([dbc.Col([html.H3('Equipos Habilitados')])]),
                ###########################################################

                ###########################################################
                dbc.Row([dbc.Col([html.Div(id='tabla_habilitados', style={'margin-top': '10px'}),
                         dcc.Interval(id='interval_tabla_habilitados', interval=10000, n_intervals=0),

                            ], width=6),
                         dbc.Col([dcc.Dropdown(id='menu_habilitados', value='',
                                                  disabled=False, clearable=False,
                                                  placeholder='Seleccione Equipo',
                                                  style={'width': '100%', 'color': 'black',
                                                         'margin-top': '15px', 'font-size': '20px'}),
                                        dcc.Interval(id='interval_menu_habilitados', interval=20000,n_intervals=0),

                             ], width=4),
                         dbc.Col([dbc.Row([dbc.Button('Deshabilitar', color="info", id='btn_deshabilitar', n_clicks=0,disabled=False,
                                         style={'margin-left': '1px', 'margin-top': '15px'})]),
                                  dbc.Row([html.Div(id='result_habilitados')])

                            ], width=2)
                         ]),
                ######################################################################

            ])], color='#1c2833',
            style={"width": "55rem", 'border': 'black 2px solid', 'margin-left': '10px', 'text-align': 'center',
                   'margin-top': '10px'}
        )], width=6),
        ########################################################################################3



dbc.Col([dbc.Card([
            dbc.CardBody([
                dbc.Row([dbc.Col([html.H3('Equipos Deshabilitados')])]),
                ###########################################################

                ###########################################################
                dbc.Row([dbc.Col([html.Div(id='tabla_deshabilitados', style={'margin-top': '10px'}),
                         dcc.Interval(id='interval_tabla_deshabilitados', interval=10000, n_intervals=0),

                            ], width=6),
                         dbc.Col([dcc.Dropdown(id='menu_deshabilitados', value='',
                                                  disabled=False, clearable=False,
                                                  placeholder='Seleccione Equipo',
                                                  style={'width': '100%', 'color': 'black',
                                                         'margin-top': '15px', 'font-size': '20px'}),
                                            dcc.Interval(id='interval_menu_deshabilitados', interval=20000,n_intervals=0),

                             ], width=4),
                         dbc.Col([dbc.Row([dbc.Button('Habilitar', color="success", id='btn_habilitar', n_clicks=0,disabled=False,
                                         style={'margin-left': '1px', 'margin-top': '15px'})]),
                                  dbc.Row([html.Div(id='result_deshabilitados')])

                            ], width=2)
                        ]),
                ######################################################################

            ])], color='#1c2833',
            style={"width": "55rem", 'border': 'black 2px solid', 'margin-left': '10px', 'text-align': 'center',
                   'margin-top': '10px'}
        )], width=6),
        ########################################################################################3

    ]),
    ########################################################################################
dbc.Row([dbc.Col([html.Div(id='res1_habilitados')])]),
dbc.Row([dbc.Col([html.Div(id='res1_deshabilitados')])]),
])

########################################callback MENU HABILITADOS
@app.callback(Output('menu_habilitados', 'options'),
[Input('interval_menu_habilitados', 'n_intervals')], )
def menu_habilitados(id):
    print()
    try:
        url = f"http://{host}:{port}/equipos_tensor?estado=1"
        response = requests.get(url)

        salida_json = response.json()
        print(salida_json)

        lista=salida_json
        return [{'label': i, 'value': i} for i in lista]
    except:
        return ''

########################################callback MENU DESHABILITADOS
@app.callback(Output('menu_deshabilitados', 'options'),
[Input('interval_menu_deshabilitados', 'n_intervals')], )
def menu_deshabilitados(id):
    print()
    try:
        url = f"http://{host}:{port}/equipos_tensor?estado=0"
        response = requests.get(url)

        salida_json = response.json()

        lista=salida_json
        return [{'label': i, 'value': i} for i in lista]
    except:
        return ''


############################################################### TABLA HABILITADOS
@app.callback(Output('tabla_habilitados', 'children'),
    [Input('interval_tabla_habilitados', 'n_intervals')])
def tabla_habilitados(id):
    print("#######$$$$$$$$$$$$$$$#############################")
    try:
        url = f"http://{host}:{port}/equipos_tensor?estado=1&descripcion=1"
        #################################3

        response = requests.get(url)
        salida_json = response.json()

        df = pd.DataFrame(salida_json)




        #print('df2',df_2)
        return dash_table.DataTable(

                                columns=[{'id': c, 'name': c} for c in df.columns],
                                data=df.to_dict('records'),
                                id='datatable_select_h2',

                                style_header={'backgroundColor': 'green',
                                              'color': 'white',
                                              'font-size': '20px',
                                              'font-weight': 'bolder',
                                              'font-family': 'sans-serif '},
                                style_cell={
                                    'backgroundColor': 'black',
                                    # 'padding-top': '5px', 'padding-bottom': '5px',
                                    'font-size': '18px',
                                    'color': 'white',
                                             'height': 'auto',
                                    #'overflow': 'hidden',
                                    #'textOverflow': 'ellipsis',
                                    'text-align': 'center',
                                    'font-weight': 'bolder',
                                    'font-family': 'sans-serif ',
                                    'whiteSpace': 'normal',
                                     #'minWidth': '180px', 'width': '180px', 'maxWidth': '180px'

                                },

                                style_cell_conditional=[
                                    {'if': {'column_id': 'INICIO-FIN'},
                                     'width': '180px'},
                                    {'if': {'column_id': 'MOTIVO'},
                                     'font-size': '15px',
                                     },
                                    {'if': {'column_id': 'MOTIVO'},
                                     'width': '180px'},
        {
                'if': {'column_id': 'MOTIVO'},  # columna específica
                'textAlign': 'left',  # opciones: 'left', 'center', 'right', 'justify'

            }

                                ],
            #style_table={'height': '280px', 'overflowY': 'auto'}

                            ),

    except Exception as e:
        print(f"excepcion en result   es {e}")
        return ''

############################################################### TABLA DESHABILITADOS
@app.callback(Output('tabla_deshabilitados', 'children'),
    [Input('interval_tabla_deshabilitados', 'n_intervals')])
def tabla_deshabilitados(id):
    print("#######$$$$$$$$$$$$$$$#############################")
    try:
        url = f"http://{host}:{port}/equipos_tensor?estado=0&descripcion=1"
        #################################3

        response = requests.get(url)
        salida_json = response.json()

        df = pd.DataFrame(salida_json)

        return dash_table.DataTable(

                                columns=[{'id': c, 'name': c} for c in df.columns],
                                data=df.to_dict('records'),
                                id='datatable_select_h2',

                                style_header={'backgroundColor': 'red',
                                              'color': 'white',
                                              'font-size': '20px',
                                              'font-weight': 'bolder',
                                              'font-family': 'sans-serif '},
                                style_cell={
                                    'backgroundColor': 'black',
                                    # 'padding-top': '5px', 'padding-bottom': '5px',
                                    'font-size': '18px',
                                    'color': 'white',
                                             'height': 'auto',
                                    #'overflow': 'hidden',
                                    #'textOverflow': 'ellipsis',
                                    'text-align': 'center',
                                    'font-weight': 'bolder',
                                    'font-family': 'sans-serif ',
                                    'whiteSpace': 'normal',
                                     #'minWidth': '180px', 'width': '180px', 'maxWidth': '180px'

                                },

                                style_cell_conditional=[
                                    {'if': {'column_id': 'INICIO-FIN'},
                                     'width': '180px'},
                                    {'if': {'column_id': 'MOTIVO'},
                                     'font-size': '15px',
                                     },
                                    {'if': {'column_id': 'MOTIVO'},
                                     'width': '180px'},
        {
                'if': {'column_id': 'MOTIVO'},  # columna específica
                'textAlign': 'left',  # opciones: 'left', 'center', 'right', 'justify'

            }

                                ],
            #style_table={'height': '280px', 'overflowY': 'auto'}

                            ),

    except Exception as e:
        print(f"excepcion en result   es {e}")
        return ''

###################################  POST CAMBIO DE ESTADO
@app.callback([Output('res1_habilitados', 'children'),
               Output('result_habilitados', 'children')],
    [Input('btn_deshabilitar', 'n_clicks'),],
              [State('menu_habilitados','value')])
def deshabilitar(n_clicks, menu):
    print()
    if n_clicks > 0:

        if not menu :
            return '', html.H4('Debe Completar Todos los Campos', style={'color': 'red'})


        else:

            payload = {

                'id_tensor': menu,  ##
                'estado': 0,

            }

            r = requests.post(url_cambio_estado, json=payload)
            response_dict = json.loads(r.text)
            print('respuesta post deshabiitar', response_dict)


            return msj(),''
    else:
        return '',''


###################################  POST CAMBIO DE ESTADO D
@app.callback([Output('res1_deshabilitados', 'children'),
               Output('result_deshabilitados', 'children')],
    [Input('btn_habilitar', 'n_clicks'),],
              [State('menu_deshabilitados','value')])
def habilitar(n_clicks, menu):
    print()
    if n_clicks > 0:

        if not menu :
            return '', html.H4('Debe Completar Todos los Campos', style={'color': 'red'})


        else:

            payload = {

                'id_tensor': menu,  ##
                'estado': 1,

            }

            r = requests.post(url_cambio_estado, json=payload)
            response_dict = json.loads(r.text)
            print('respuesta post habilitar', response_dict)


            return msj(),''
    else:
        return '',''


########################################MENSAJE MODAL
@app.callback(
    Output("modal", "is_open"),
    [Input("open", "n_clicks"), Input("close", "n_clicks")],
    [State("modal", "is_open")],
)
def toggle_modal(n1, n2, is_open):
    if n1 or n2:
        return not is_open
    return is_open


def msj():

    return html.Div(
    [
        dbc.Button("Open modal", id="open", n_clicks=1,style={'display':'none'}),
        dbc.Modal(
            [
                dbc.ModalHeader("Vesat"),
                dbc.ModalBody("Estado Cambiado Correctamente"),
                dbc.ModalFooter(
                    dbc.Button(
                        "Close", id="close", className="ml-auto", n_clicks=0
                    )
                ),
            ],
            id="modal",
            is_open=False,
        ),
    ]
)