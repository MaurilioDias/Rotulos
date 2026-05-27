// ==========================================
// ELEMENTOS HTML
// ==========================================

const selectRota =
    document.getElementById(
        'select_rota'
    )

const selectCidade =
    document.getElementById(
        'select_cidade'
    )

const tabelaBody =
    document.querySelector(
        '#tabela_rotas tbody'
    )

const btnLimpar =
    document.getElementById(
        'btn_limpar'
    )

const inputPesquisa =
    document.getElementById(
        'input_pesquisa'
    )

const btnGerarPdf =
    document.getElementById(
        'btn_gerar_pdf'
    )


// ==========================================
// LISTA GLOBAL
// ==========================================

let tabelaAtual = []



// ==========================================
// ATUALIZAR ÍNDICES
// ==========================================

function atualizarIndices() {

    const linhas =
        tabelaBody.querySelectorAll(
            'tr'
        )

    linhas.forEach(
        (linha, index) => {

            const colunaIndice =
                linha.querySelector(
                    '.col-index'
                )

            if (colunaIndice) {

                colunaIndice.textContent =
                    index + 1
            }

        }
    )

}


// ==========================================
// CARREGAR DADOS
// ==========================================

function carregarDados() {

    const rota =
        selectRota.value

    const cidade =
        selectCidade.value

    const pesquisa =
        inputPesquisa
            ? inputPesquisa.value
            : ''

    // ======================================
    // VALIDAÇÃO
    // ======================================

    if (!rota) {

        tabelaBody.innerHTML = ''

        selectCidade.innerHTML =
            '<option value="">Cidade</option>'

        selectCidade.disabled = true

        if (inputPesquisa) {

            inputPesquisa.disabled = true

            inputPesquisa.value = ''
        }

        tabelaAtual = []

        return
    }

    // ======================================
    // FETCH
    // ======================================

    fetch(

        `/filtrar_dados?rota=${encodeURIComponent(rota)}&cidade=${encodeURIComponent(cidade)}&pesquisa=${encodeURIComponent(pesquisa)}`

    )

    .then(response => response.json())

    .then(data => {

        // ==================================
        // CIDADES
        // ==================================

        selectCidade.innerHTML =
            '<option value="">Cidade</option>'

        data.cidades.forEach(cidade => {

            const option =
                document.createElement(
                    'option'
                )

            option.value = cidade

            option.textContent = cidade

            selectCidade.appendChild(
                option
            )

        })

        selectCidade.disabled = false

        // ==================================
        // PESQUISA
        // ==================================

        if (inputPesquisa) {

            inputPesquisa.disabled = false
        }

        // ==================================
        // TABELA
        // ==================================

        tabelaBody.innerHTML = ''

        tabelaAtual = data.tabela

        data.tabela.forEach((item, index) => {

            const tr =
                document.createElement(
                    'tr'
                )

            tr.innerHTML = `

                 <td class="col-index">
                    ${index + 1}
                 </td>

                <td>${item.localizacao}</td>

                <td>${item.cidade}</td>

                <td>${item.destinatario}</td>

                <td>${item.cep}</td>

                <td>

                    <button
                        class="btn-pdf"
                    >
                        PDF
                    </button>

                </td>

                <td>

                    <button
                        class="btn-remover"
                    >
                        Remover
                    </button>

                </td>
            `

            // ==============================
            // BOTÃO PDF
            // ==============================

            tr.querySelector(
                '.btn-pdf'
            )

            .addEventListener(
                'click',
                () => {

                    gerarPdfIndividual(
                        item
                    )

                }
            )

            // ==============================
            // BOTÃO REMOVER
            // ==============================

            tr.querySelector(
                '.btn-remover'
            )

            .addEventListener(
                'click',
                () => {

                    tr.remove()
                    atualizarIndices()

                    tabelaAtual =
                        tabelaAtual.filter(
                            registro =>
                                registro !== item
                        )

                }
            )

            tabelaBody.appendChild(
                tr
            )

        })

        atualizarIndices()

    })

    .catch(error => {

        console.error(
            'Erro:',
            error
        )

    })

}


// ==========================================
// PDF INDIVIDUAL
// ==========================================

function gerarPdfIndividual(dados) {

    fetch(

        '/gerar_pdf_individual',

        {

            method: 'POST',

            headers: {

                'Content-Type':
                    'application/json'
            },

            body: JSON.stringify(
                dados
            )

        }

    )

    .then(response => response.blob())

    .then(blob => {

        const url =
            window.URL.createObjectURL(
                blob
            )

        window.open(
            url,
            '_blank'
        )

    })

    .catch(error => {

        console.error(
            'Erro PDF:',
            error
        )

    })

}


// ==========================================
// PDF EM LOTE
// ==========================================

if (btnGerarPdf) {

    btnGerarPdf.addEventListener(
        'click',
        () => {

            // ==============================
            // SEM REGISTROS
            // ==============================

            if (
                tabelaAtual.length === 0
            ) {

                alert(
                    'Nenhum registro carregado.'
                )

                return
            }

            // ==============================
            // LIMITE
            // ==============================

            if (
                tabelaAtual.length > 18
            ) {

                alert(
                    'Limite máximo: 18 rótulos.'
                )

                return
            }

            // ==============================
            // GERAR PDF
            // ==============================

            fetch(

                '/gerar_pdf_lote',

                {

                    method: 'POST',

                    headers: {

                        'Content-Type':
                            'application/json'
                    },

                    body: JSON.stringify(
                        tabelaAtual
                    )

                }

            )

            .then(response => {

                if (!response.ok) {

                    throw new Error(
                        'Erro ao gerar PDF.'
                    )
                }

                return response.blob()

            })

            .then(blob => {

                const url =
                    window.URL.createObjectURL(
                        blob
                    )

                window.open(
                    url,
                    '_blank'
                )

            })

            .catch(error => {

                console.error(
                    'Erro PDF lote:',
                    error
                )

            })

        }
    )

}


// ==========================================
// EVENTO ROTA
// ==========================================

selectRota.addEventListener(
    'change',
    () => {

        selectCidade.value = ''

        if (inputPesquisa) {

            inputPesquisa.value = ''
        }

        carregarDados()

    }
)


// ==========================================
// EVENTO CIDADE
// ==========================================

selectCidade.addEventListener(
    'change',
    carregarDados
)


// ==========================================
// EVENTO PESQUISA
// ==========================================

if (inputPesquisa) {

    inputPesquisa.addEventListener(
        'keyup',
        carregarDados
    )

}


// ==========================================
// LIMPAR SELEÇÃO
// ==========================================

btnLimpar.addEventListener(
    'click',
    () => {

        // ==============================
        // LIMPAR ROTA
        // ==============================

        selectRota.value = ''

        // ==============================
        // LIMPAR CIDADE
        // ==============================

        selectCidade.innerHTML =
            '<option value="">Cidade</option>'

        selectCidade.disabled = true

        // ==============================
        // LIMPAR PESQUISA
        // ==============================

        if (inputPesquisa) {

            inputPesquisa.value = ''

            inputPesquisa.disabled = true
        }

        // ==============================
        // LIMPAR TABELA
        // ==============================

        tabelaBody.innerHTML = ''

        tabelaAtual = []

    }
)