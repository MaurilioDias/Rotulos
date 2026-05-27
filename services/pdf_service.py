from io import BytesIO
import os

from flask import current_app

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import simpleSplit


# ==========================================
# CONFIGURAÇÕES GERAIS
# ==========================================

MARGEM = 5 * mm
ESPACO_CORTE = 15 * mm
LARGURA_PAGINA, ALTURA_PAGINA = A4
LARGURA_ROTULO = (
        LARGURA_PAGINA - (MARGEM * 2)
)

ALTURA_ROTULO = (
        (
                ALTURA_PAGINA -
                (MARGEM * 2) -
                ESPACO_CORTE
        ) / 2
)


# ==========================================
# DESENHAR RÓTULO
# ==========================================

def desenhar_rotulo(
        pdf,
        x,
        y,
        largura,
        altura,
        dados
):

    pdf.setLineWidth(0.6)

    margem_texto = 2 * mm

    # ======================================
    # DADOS
    # ======================================

    se_origem = str(
        dados.get(
            'se_origem',
            ''
        )
    )

    unidade_origem = str(
        dados.get(
            'unidade_origem',
            ''
        )
    )

    destinatario = str(
        dados.get(
            'destinatario',
            ''
        )
    )

    endereco = str(
        dados.get(
            'endereco',
            ''
        )
    )

    cidade = str(
        dados.get(
            'cidade',
            ''
        )
    )

    cep = str(
        dados.get(
            'cep',
            ''
        )
    )

    localizacao = str(
        dados.get(
            'localizacao',
            ''
        )
    )

    rota = str(
        dados.get(
            'rota',
            ''
        )
    )

    # ======================================
    # BORDA EXTERNA
    # ======================================

    pdf.rect(
        x,
        y,
        largura,
        altura
    )

    # ======================================
    # TOPO
    # ======================================

    altura_topo = 14 * mm
    y_topo = y + altura - altura_topo

    pdf.rect(
        x,
        y_topo,
        largura,
        altura_topo
    )

    # ======================================
    # COLUNAS TOPO
    # ======================================

    largura_logo = 28 * mm
    largura_se = 40 * mm
    x_logo = x + largura_logo
    x_se = x + largura - largura_se

    # Linha vertical logo
    pdf.line(
        x_logo,
        y_topo,
        x_logo,
        y + altura
    )

    # Linha vertical SE
    pdf.line(
        x_se,
        y_topo,
        x_se,
        y + altura
    )

    # ======================================
    # LOGO CORREIOS
    # ======================================

    caminho_logo = os.path.join(
        current_app.root_path,
        'static',
        'img',
        'correios.png'
    )

    if os.path.exists(caminho_logo):
        margem_logo = 1 * mm
        pdf.drawImage(
            caminho_logo,
            x + margem_logo,
            y_topo + margem_logo,
            width=largura_logo - (margem_logo * 2),
            height=altura_topo - (margem_logo * 2),
            preserveAspectRatio=False,
            mask='auto'
        )

    # ======================================
    # UNIDADE ORIGEM
    # ======================================

    pdf.setFont(
        'Helvetica',
        8
    )

    pdf.drawString(
        x_logo + margem_texto,
        y + altura - 4 * mm,
        'Cidade Origem'
    )

    pdf.setFont(
        'Helvetica',
        14
    )

    pdf.drawString(
        x_logo + margem_texto,
        y + altura - 12 * mm,
        unidade_origem
    )

    # ======================================
    # SE ORIGEM
    # ======================================

    pdf.setFont(
        'Helvetica',
        8
    )

    pdf.drawString(
        x_se + margem_texto,
        y + altura - 4 * mm,
        'SE Origem'
    )

    pdf.setFont(
        'Helvetica',
        14
    )

    pdf.drawString(
        x_se + margem_texto,
        y + altura - 12 * mm,
        se_origem
    )

    # ======================================
    # ÁREA INFERIOR
    # ======================================

    altura_cidade = 18 * mm
    altura_rodape = 18 * mm
    altura_total_inferior = (
            altura_cidade +
            altura_rodape
    )

    y_inferior = y

    # ======================================
    # DESTINATÁRIO
    # ======================================

    altura_destinatario = (
            altura -
            altura_topo -
            altura_total_inferior
    )

    y_destinatario = (
            y_inferior +
            altura_total_inferior
    )

    pdf.rect(
        x,
        y_destinatario,
        largura,
        altura_destinatario
    )

    # ======================================
    # TÍTULO DESTINATÁRIO
    # ======================================

    pdf.setFont(
        'Helvetica',
        8
    )

    pdf.drawCentredString(
        x + (largura / 2),
        y_destinatario +
        altura_destinatario -
        5 * mm,
        'Destinatário'
    )

    # ======================================
    # CONFIGURAÇÕES TEXTO
    # ======================================

    fonte_destinatario = 44
    fonte_endereco = 14
    altura_linha_destinatario = 17 * mm
    altura_linha_endereco = 0 * mm
    espaco_entre_blocos = -8 * mm
    largura_texto = largura - 10 * mm

    # ======================================
    # DESTINATÁRIO
    # ======================================

    linhas_destinatario = simpleSplit(
        destinatario,
        'Helvetica-Bold',
        fonte_destinatario,
        largura_texto
    )

    # ======================================
    # ENDEREÇO
    # ======================================

    linhas_endereco = simpleSplit(
        endereco,
        'Helvetica',
        fonte_endereco,
        largura_texto
    )

    # ======================================
    # ALTURA TOTAL DOS TEXTOS
    # ======================================

    altura_total_destinatario = (
            len(linhas_destinatario) *
            altura_linha_destinatario
    )

    altura_total_endereco = (
            len(linhas_endereco) *
            altura_linha_endereco
    )

    altura_total_textos = (
            altura_total_destinatario +
            espaco_entre_blocos +
            altura_total_endereco
    )

    # ======================================
    # POSIÇÃO CENTRALIZADA
    # ======================================

    # ======================================
    # MARGEM SUPERIOR
    # ======================================

    margem_topo_destinatario = -10 * mm

    # ======================================
    # ÁREA ÚTIL DA CÉLULA
    # ======================================

    altura_util = (
            altura_destinatario -
            margem_topo_destinatario
    )

    # ======================================
    # CENTRALIZAÇÃO
    # ======================================

    y_texto = (
            y_destinatario +
            margem_topo_destinatario +
            (
                    altura_util / 2
            ) +
            (
                    altura_total_textos / 2
            ) -
            3 * mm
    )






    # ======================================
    # DESENHAR DESTINATÁRIO
    # ======================================

    for linha in linhas_destinatario:

        pdf.setFont(
            'Helvetica-Bold',
            fonte_destinatario
        )

        pdf.drawCentredString(
            x + (largura / 2),
            y_texto,
            linha
        )

        y_texto -= altura_linha_destinatario

    # Espaço entre blocos

    y_texto -= espaco_entre_blocos

    # ======================================
    # DESENHAR ENDEREÇO
    # ======================================

    for linha in linhas_endereco:

        pdf.setFont(
            'Helvetica',
            fonte_endereco
        )

        pdf.drawCentredString(
            x + (largura / 2),
            y_texto,
            linha
        )

        y_texto -= altura_linha_endereco

    # ======================================
    # ÁREA INFERIOR
    # ======================================

    pdf.rect(
        x,
        y_inferior,
        largura,
        altura_total_inferior
    )

    # ======================================
    # COLUNA ROTA
    # ======================================

    largura_rota = 40 * mm

    x_rota = x + largura - largura_rota

    pdf.line(
        x_rota,
        y_inferior,
        x_rota,
        y_inferior + altura_total_inferior
    )

    # ======================================
    # DIVISÃO CEP / LOCALIZAÇÃO
    # ======================================

    y_divisao = y_inferior + altura_rodape

    pdf.line(
        x,
        y_divisao,
        x_rota,
        y_divisao
    )

    # ======================================
    # DIVISÃO CEP
    # ======================================

    largura_cep = 35 * mm

    x_cep = x + largura_cep

    pdf.line(
        x_cep,
        y_inferior,
        x_cep,
        y_divisao
    )

    # ======================================
    # TÍTULOS
    # ======================================

    pdf.setFont(
        'Helvetica',
        8
    )

    pdf.drawString(
        x + margem_texto,
        y_divisao + altura_cidade - 5 * mm,
        'Cidade de destino'
    )

    pdf.drawString(
        x_rota + margem_texto,
        y_inferior + altura_total_inferior - 5 * mm,
        'Rota'
    )

    pdf.drawString(
        x + margem_texto,
        y_inferior + altura_rodape - 5 * mm,
        'CEP'
    )

    pdf.drawString(
        x_cep + margem_texto,
        y_inferior + altura_rodape - 5 * mm,
        'Localização'
    )

    # ======================================
    # DADOS
    # ======================================

    pdf.setFont(
        'Helvetica-Bold',
        20
    )

    pdf.drawString(
        x + margem_texto,
        y_divisao + 4 * mm,
        cidade
    )

    # ======================================
    # ROTA
    # ======================================

    fonte_rota = 50

    pdf.setFont(
        'Helvetica-Bold',
        fonte_rota
    )

    y_rota = (
            y_inferior +
            (altura_total_inferior / 2) -
            (fonte_rota / 2)
    )

    pdf.drawCentredString(
        x_rota + (largura_rota / 2),
        y_rota,
        rota
    )

    # ======================================
    # CEP
    # ======================================

    pdf.setFont(
        'Helvetica-Bold',
        20
    )

    pdf.drawString(
        x + margem_texto,
        y + 4 * mm,
        cep
    )

    # ======================================
    # LOCALIZAÇÃO
    # ======================================

    pdf.setFont(
        'Helvetica-Bold',
        20
    )

    pdf.drawString(
        x_cep + margem_texto,
        y + 4 * mm,
        localizacao
    )


# ==========================================
# MARCA DE CORTE
# ==========================================

def desenhar_marca_corte(pdf):

    centro_y = ALTURA_PAGINA / 2

    inicio_x = MARGEM

    fim_x = LARGURA_PAGINA - MARGEM

    pdf.setDash(4, 3)

    pdf.setLineWidth(0.6)

    pdf.line(
        inicio_x,
        centro_y,
        fim_x,
        centro_y
    )

    pdf.setDash()


# ==========================================
# GERAR PDF
# ==========================================

def gerar_pdf_rotulos(lista_dados):

    buffer = BytesIO()

    pdf = canvas.Canvas(
        buffer,
        pagesize=A4
    )

    # ======================================
    # POSIÇÕES DOS RÓTULOS
    # ======================================

    y_rotulo_inferior = MARGEM

    y_rotulo_superior = (
            y_rotulo_inferior +
            ALTURA_ROTULO +
            ESPACO_CORTE
    )

    # ======================================
    # UMA PÁGINA POR REGISTRO
    # ======================================

    for dados in lista_dados:

        # ==================================
        # RÓTULO SUPERIOR
        # ==================================

        desenhar_rotulo(
            pdf,
            MARGEM,
            y_rotulo_superior,
            LARGURA_ROTULO,
            ALTURA_ROTULO,
            dados
        )

        # ==================================
        # RÓTULO INFERIOR
        # ==================================

        desenhar_rotulo(
            pdf,
            MARGEM,
            y_rotulo_inferior,
            LARGURA_ROTULO,
            ALTURA_ROTULO,
            dados
        )

        # ==================================
        # LINHA DE CORTE
        # ==================================

        desenhar_marca_corte(pdf)

        # ==================================
        # NOVA PÁGINA
        # ==================================

        pdf.showPage()

    # ======================================
    # FINALIZAR PDF
    # ======================================

    pdf.save()

    buffer.seek(0)

    return buffer.getvalue()