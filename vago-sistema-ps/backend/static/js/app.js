// URL base da API do backend (mesmo servidor Flask que serve essa pagina)
const API = "/api";

// funcao auxiliar para pegar um elemento pelo id
function $(id) {
    return document.getElementById(id);
}

// funcao auxiliar para chamar a API e tratar erro
async function req(url, opcoes) {
    const resposta = await fetch(API + url, opcoes);
    const dados = await resposta.json();

    if (!resposta.ok) {
        throw new Error(dados.erro || "Erro na requisicao");
    }

    return dados;
}

// mostra uma secao e esconde as outras
function show(id) {
    const secoes = document.querySelectorAll("section");
    for (let i = 0; i < secoes.length; i++) {
        secoes[i].hidden = true;
    }
    $(id).hidden = false;
}

// evita problema de HTML ao mostrar texto vindo da API
function esc(texto) {
    if (texto === null || texto === undefined) {
        texto = "";
    }
    return String(texto)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
}

// ---------- restaurantes ----------

async function buscarRestaurantes() {
    try {
        const params = new URLSearchParams();

        if ($("termo").value) params.set("termo", $("termo").value);
        if ($("categoria").value) params.set("categoria", $("categoria").value);
        if ($("capacidade").value) params.set("capacidade", $("capacidade").value);
        if ($("ordem").value) params.set("ordem", $("ordem").value);

        const lista = await req("/restaurantes/buscar?" + params);

        let html = "";
        for (const r of lista) {
            html += "<div class='card'>";
            html += "<b>" + esc(r.nome) + "</b> - " + esc(r.categoria || "");
            html += "<div class='muted'>" + esc(r.endereco) + " - Nota " + r.media_avaliacao;
            html += " (" + r.qtd_avaliacoes + ") - capacidade " + r.capacidade_max + "</div>";
            html += "</div>";
        }

        $("listaRestaurantes").innerHTML = html || "Nenhum restaurante encontrado.";
    } catch (erro) {
        alert(erro.message);
    }
}

// ---------- reservas ----------

async function disponibilidade() {
    try {
        const params = new URLSearchParams({
            restaurante_id: $("rid").value,
            data_reserva: $("data").value,
            pessoas: $("pessoas").value
        });

        const mesas = await req("/reservas/disponibilidade?" + params);

        let html = "";
        for (const mesa of mesas) {
            html += "<button onclick='reservar(" + mesa.id + ")'>";
            html += "Mesa " + mesa.numero + " (" + mesa.capacidade + " lugares)</button> ";
        }

        $("mesas").innerHTML = html || "Nenhuma mesa disponivel.";
    } catch (erro) {
        alert(erro.message);
    }
}

async function reservar(mesaId) {
    try {
        const corpo = {
            cliente_id: Number($("cid").value),
            restaurante_id: Number($("rid").value),
            mesa_id: mesaId,
            data_reserva: $("data").value,
            pessoas: Number($("pessoas").value)
        };

        const resultado = await req("/reservas", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(corpo)
        });

        $("mesas").innerHTML = "<p>Reserva criada: " + esc(JSON.stringify(resultado)) + "</p>";
    } catch (erro) {
        alert(erro.message);
    }
}

// ---------- fila de espera ----------

async function entrarFila() {
    try {
        const corpo = {
            cliente_id: Number($("fcid").value),
            restaurante_id: Number($("frid").value),
            pessoas: Number($("fpessoas").value)
        };

        const resultado = await req("/fila", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(corpo)
        });

        $("filaResult").innerHTML = "<pre>" + esc(JSON.stringify(resultado, null, 2)) + "</pre>";
    } catch (erro) {
        alert(erro.message);
    }
}

async function posicaoFila() {
    try {
        const restauranteId = $("frid").value;
        const resultado = await req("/fila/" + restauranteId + "/posicao");
        $("filaResult").innerHTML = "<pre>" + esc(JSON.stringify(resultado, null, 2)) + "</pre>";
    } catch (erro) {
        alert(erro.message);
    }
}

// ---------- cardapio ----------

async function buscarCardapio() {
    try {
        const restauranteId = $("crid").value;
        const params = new URLSearchParams();
        if ($("ctermo").value) params.set("termo", $("ctermo").value);

        const itens = await req("/cardapios/" + restauranteId + "?" + params);

        let html = "";
        for (const item of itens) {
            html += "<div class='card'><b>" + esc(item.nome) + "</b> - R$ " + item.preco;
            html += "<br>" + esc(item.descricao || "") + "</div>";
        }

        $("cardapioResult").innerHTML = html || "Nenhum item.";
    } catch (erro) {
        alert(erro.message);
    }
}

// ---------- promocoes ----------

async function buscarPromocoes() {
    try {
        let url = "/promocoes/ativas";
        if ($("prid").value) {
            url += "?restaurante_id=" + $("prid").value;
        }

        const promocoes = await req(url);

        let html = "";
        for (const promo of promocoes) {
            html += "<div class='card'><b>" + esc(promo.titulo) + "</b> - " + promo.percentual_desconto + "%";
            html += "<br>" + esc(promo.descricao || "") + "</div>";
        }

        $("promocoesResult").innerHTML = html || "Nenhuma promocao ativa.";
    } catch (erro) {
        alert(erro.message);
    }
}

// ---------- relatorios ----------

async function relatorio() {
    try {
        const params = new URLSearchParams({
            restaurante_id: $("rrid").value,
            inicio: $("inicio").value,
            fim: $("fim").value
        });

        const ocupacao = await req("/relatorios/ocupacao?" + params);
        const resumo = await req("/relatorios/resumo?" + params);

        let html = "<h3>Resumo</h3>";
        html += "<pre>" + esc(JSON.stringify(resumo, null, 2)) + "</pre>";
        html += "<h3>Ocupacao por dia</h3>";
        html += "<pre>" + esc(JSON.stringify(ocupacao, null, 2)) + "</pre>";

        $("relatorioResult").innerHTML = html;
    } catch (erro) {
        alert(erro.message);
    }
}

// carrega a lista de restaurantes assim que a pagina abre
buscarRestaurantes();
