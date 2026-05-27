from flask import (
    Flask,
    render_template,
    jsonify,
    request,
    Response
)

from services.excel_service import (
    carregar_rotas,
    filtrar_dados
)

from services.pdf_service import (
    gerar_pdf_rotulos
)


# ==========================================
# FLASK
# ==========================================

app = Flask(__name__)


# ==========================================
# PÁGINA INICIAL
# ==========================================

@app.route('/')
def index():

    rotas = carregar_rotas()

    return render_template(
        'index.html',
        rotas=rotas
    )


# ==========================================
# FILTRAR DADOS
# ==========================================

@app.route('/filtrar_dados')
def rota_dados():

    rota = request.args.get(
        'rota',
        ''
    )

    cidade = request.args.get(
        'cidade',
        ''
    )

    pesquisa = request.args.get(
        'pesquisa',
        ''
    )

    resultado = filtrar_dados(
        rota=rota,
        cidade=cidade,
        pesquisa=pesquisa
    )

    return jsonify(resultado)


# ==========================================
# PDF INDIVIDUAL
# ==========================================

@app.route(
    '/gerar_pdf_individual',
    methods=['POST']
)
def gerar_pdf_individual():

    dados = request.get_json()

    pdf = gerar_pdf_rotulos(
        [dados]
    )

    return Response(

        pdf,

        mimetype='application/pdf',

        headers={

            'Content-Disposition':
                'inline; filename=rotulo.pdf'
        }
    )


# ==========================================
# PDF EM LOTE
# ==========================================

@app.route(
    '/gerar_pdf_lote',
    methods=['POST']
)
def gerar_pdf_lote():

    lista_dados = request.get_json()

    # ======================================
    # VALIDAÇÃO
    # ======================================

    if not lista_dados:

        return jsonify({

            'erro':
                'Nenhum registro enviado.'

        }), 400

    # ======================================
    # LIMITE MÁXIMO
    # ======================================

    if len(lista_dados) > 18:

        return jsonify({

            'erro':
                'Limite máximo permitido: 18 rótulos.'

        }), 400

    # ======================================
    # GERAR PDF
    # ======================================

    pdf = gerar_pdf_rotulos(
        lista_dados
    )

    return Response(

        pdf,

        mimetype='application/pdf',

        headers={

            'Content-Disposition':
                'inline; filename=rotulos.pdf'
        }
    )


# ==========================================
# EXECUÇÃO
# ==========================================

if __name__ == '__main__':

    app.run(
        debug=True
    )