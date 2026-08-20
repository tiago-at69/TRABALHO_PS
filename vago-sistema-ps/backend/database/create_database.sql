-- VAGO - PostgreSQL schema + stored functions/procedures
-- As consultas não-CRUD da API são encapsuladas aqui.
CREATE TABLE IF NOT EXISTS clientes (
 id SERIAL PRIMARY KEY, nome VARCHAR(120) NOT NULL, email VARCHAR(160) UNIQUE NOT NULL,
 telefone VARCHAR(30), criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS restaurantes (
 id SERIAL PRIMARY KEY, nome VARCHAR(150) NOT NULL, endereco VARCHAR(250) NOT NULL,
 telefone VARCHAR(30), categoria VARCHAR(80), criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS mesas (
 id SERIAL PRIMARY KEY, restaurante_id INTEGER NOT NULL REFERENCES restaurantes(id) ON DELETE CASCADE,
 numero INTEGER NOT NULL, capacidade INTEGER NOT NULL CHECK(capacidade>0), ativa BOOLEAN NOT NULL DEFAULT TRUE,
 UNIQUE(restaurante_id,numero)
);
CREATE TABLE IF NOT EXISTS reservas (
 id SERIAL PRIMARY KEY, cliente_id INTEGER NOT NULL REFERENCES clientes(id) ON DELETE CASCADE,
 restaurante_id INTEGER NOT NULL REFERENCES restaurantes(id) ON DELETE CASCADE,
 mesa_id INTEGER REFERENCES mesas(id) ON DELETE SET NULL, data_reserva TIMESTAMP NOT NULL,
 quantidade_pessoas INTEGER NOT NULL CHECK(quantidade_pessoas>0),
 status VARCHAR(20) NOT NULL DEFAULT 'PENDENTE' CHECK(status IN ('PENDENTE','CONFIRMADA','CANCELADA','CONCLUIDA')),
 confirmada_em TIMESTAMP, criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS cardapios (
 id SERIAL PRIMARY KEY, restaurante_id INTEGER NOT NULL REFERENCES restaurantes(id) ON DELETE CASCADE,
 nome VARCHAR(150) NOT NULL, descricao TEXT, preco NUMERIC(10,2) NOT NULL CHECK(preco>=0),
 disponivel BOOLEAN NOT NULL DEFAULT TRUE
);
CREATE TABLE IF NOT EXISTS promocoes (
 id SERIAL PRIMARY KEY, restaurante_id INTEGER NOT NULL REFERENCES restaurantes(id) ON DELETE CASCADE,
 titulo VARCHAR(150) NOT NULL, descricao TEXT, percentual_desconto NUMERIC(5,2) NOT NULL CHECK(percentual_desconto BETWEEN 0 AND 100),
 inicio TIMESTAMP NOT NULL, fim TIMESTAMP NOT NULL, ativa BOOLEAN NOT NULL DEFAULT TRUE
);
CREATE TABLE IF NOT EXISTS filas_espera (
 id SERIAL PRIMARY KEY, cliente_id INTEGER NOT NULL REFERENCES clientes(id) ON DELETE CASCADE,
 restaurante_id INTEGER NOT NULL REFERENCES restaurantes(id) ON DELETE CASCADE,
 pessoas INTEGER NOT NULL CHECK(pessoas>0), status VARCHAR(20) NOT NULL DEFAULT 'AGUARDANDO'
   CHECK(status IN ('AGUARDANDO','CHAMADO','ATENDIDO','CANCELADO')),
 entrada_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP, atendida_em TIMESTAMP
);
CREATE TABLE IF NOT EXISTS avaliacoes (
 id SERIAL PRIMARY KEY, cliente_id INTEGER NOT NULL REFERENCES clientes(id) ON DELETE CASCADE,
 restaurante_id INTEGER NOT NULL REFERENCES restaurantes(id) ON DELETE CASCADE,
 nota INTEGER NOT NULL CHECK(nota BETWEEN 1 AND 5), comentario TEXT, criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_reservas_rest_data ON reservas(restaurante_id,data_reserva);
CREATE INDEX IF NOT EXISTS idx_fila_rest_status ON filas_espera(restaurante_id,status,entrada_em);
CREATE INDEX IF NOT EXISTS idx_cardapio_rest_nome ON cardapios(restaurante_id,nome);
CREATE INDEX IF NOT EXISTS idx_promocoes_periodo ON promocoes(restaurante_id,inicio,fim);

CREATE OR REPLACE FUNCTION fn_buscar_restaurantes(
 p_termo TEXT, p_categoria TEXT, p_capacidade INTEGER, p_ordem TEXT
) RETURNS TABLE(id INTEGER,nome VARCHAR,endereco VARCHAR,categoria VARCHAR,media_avaliacao NUMERIC,qtd_avaliacoes BIGINT,capacidade_max INTEGER)
LANGUAGE SQL AS $$
 SELECT r.id,r.nome,r.endereco,r.categoria,
        COALESCE(ROUND(AVG(a.nota)::numeric,2),0) media_avaliacao,
        COUNT(a.id) qtd_avaliacoes, COALESCE(MAX(m.capacidade),0) capacidade_max
 FROM restaurantes r
 LEFT JOIN avaliacoes a ON a.restaurante_id=r.id
 LEFT JOIN mesas m ON m.restaurante_id=r.id AND m.ativa
 WHERE (p_termo IS NULL OR r.nome ILIKE '%'||p_termo||'%' OR r.endereco ILIKE '%'||p_termo||'%')
   AND (p_categoria IS NULL OR r.categoria ILIKE p_categoria)
   AND (p_capacidade IS NULL OR EXISTS(
      SELECT 1 FROM mesas mx WHERE mx.restaurante_id=r.id AND mx.ativa AND mx.capacidade>=p_capacidade))
 GROUP BY r.id,r.nome,r.endereco,r.categoria
 ORDER BY
   CASE WHEN p_ordem='nome' THEN r.nome END ASC,
   CASE WHEN p_ordem='avaliacao' THEN COALESCE(AVG(a.nota),0) END DESC,
   CASE WHEN p_ordem='capacidade' THEN COALESCE(MAX(m.capacidade),0) END DESC,
   r.nome ASC;
$$;

CREATE OR REPLACE FUNCTION fn_ranking_restaurantes(p_limite INTEGER)
RETURNS TABLE(id INTEGER,nome VARCHAR,media_avaliacao NUMERIC,qtd_avaliacoes BIGINT)
LANGUAGE SQL AS $$
 SELECT r.id,r.nome,ROUND(COALESCE(AVG(a.nota),0)::numeric,2),COUNT(a.id)
 FROM restaurantes r LEFT JOIN avaliacoes a ON a.restaurante_id=r.id
 GROUP BY r.id,r.nome ORDER BY COALESCE(AVG(a.nota),0) DESC,COUNT(a.id) DESC,r.nome LIMIT GREATEST(p_limite,1);
$$;

CREATE OR REPLACE FUNCTION fn_mesas_disponiveis(p_restaurante_id INTEGER,p_data TIMESTAMP,p_pessoas INTEGER)
RETURNS TABLE(id INTEGER,numero INTEGER,capacidade INTEGER)
LANGUAGE SQL AS $$
 SELECT m.id,m.numero,m.capacidade FROM mesas m
 WHERE m.restaurante_id=p_restaurante_id AND m.ativa AND m.capacidade>=p_pessoas
 AND NOT EXISTS (
   SELECT 1 FROM reservas r
   WHERE r.mesa_id=m.id AND r.status IN ('PENDENTE','CONFIRMADA')
     AND r.data_reserva BETWEEN p_data-INTERVAL '2 hours' AND p_data+INTERVAL '2 hours'
 )
 ORDER BY m.capacidade,m.numero;
$$;

CREATE OR REPLACE FUNCTION fn_criar_reserva(p_cliente_id INTEGER,p_restaurante_id INTEGER,p_mesa_id INTEGER,p_data TIMESTAMP,p_pessoas INTEGER)
RETURNS TABLE(id INTEGER,status VARCHAR,data_reserva TIMESTAMP,mensagem TEXT)
LANGUAGE plpgsql AS $$
DECLARE v_id INTEGER;
BEGIN
 IF NOT EXISTS(SELECT 1 FROM fn_mesas_disponiveis(p_restaurante_id,p_data,p_pessoas) x WHERE x.id=p_mesa_id)
 THEN RAISE EXCEPTION 'Mesa indisponível'; END IF;
 INSERT INTO reservas(cliente_id,restaurante_id,mesa_id,data_reserva,quantidade_pessoas,status)
 VALUES(p_cliente_id,p_restaurante_id,p_mesa_id,p_data,p_pessoas,'PENDENTE') RETURNING reservas.id INTO v_id;
 RETURN QUERY SELECT v_id,'PENDENTE'::VARCHAR,p_data,'Reserva criada. Confirme antes do horário limite.'::TEXT;
END $$;

CREATE OR REPLACE FUNCTION fn_confirmar_reserva(p_id INTEGER)
RETURNS TABLE(id INTEGER,status VARCHAR,confirmada_em TIMESTAMP)
LANGUAGE plpgsql AS $$
BEGIN
 UPDATE reservas SET status='CONFIRMADA',confirmada_em=CURRENT_TIMESTAMP
 WHERE reservas.id=p_id AND status='PENDENTE';
 IF NOT FOUND THEN RAISE EXCEPTION 'Reserva não encontrada ou já processada'; END IF;
 RETURN QUERY SELECT r.id,r.status,r.confirmada_em FROM reservas r WHERE r.id=p_id;
END $$;

CREATE OR REPLACE FUNCTION fn_cancelar_nao_confirmadas()
RETURNS TABLE(id INTEGER,status VARCHAR)
LANGUAGE SQL AS $$
 UPDATE reservas SET status='CANCELADA'
 WHERE status='PENDENTE' AND data_reserva <= CURRENT_TIMESTAMP + INTERVAL '30 minutes'
 RETURNING id,status;
$$;

CREATE OR REPLACE FUNCTION fn_entrar_fila(p_cliente_id INTEGER,p_restaurante_id INTEGER,p_pessoas INTEGER)
RETURNS TABLE(id INTEGER,posicao BIGINT,status VARCHAR)
LANGUAGE plpgsql AS $$
DECLARE v_id INTEGER;
BEGIN
 INSERT INTO filas_espera(cliente_id,restaurante_id,pessoas) VALUES(p_cliente_id,p_restaurante_id,p_pessoas) RETURNING filas_espera.id INTO v_id;
 RETURN QUERY SELECT f.id,(SELECT COUNT(*) FROM filas_espera x WHERE x.restaurante_id=f.restaurante_id AND x.status='AGUARDANDO' AND x.entrada_em<=f.entrada_em),f.status
 FROM filas_espera f WHERE f.id=v_id;
END $$;

CREATE OR REPLACE FUNCTION fn_posicao_fila(p_restaurante_id INTEGER,p_fila_id INTEGER)
RETURNS TABLE(fila_id INTEGER,cliente_id INTEGER,posicao BIGINT,pessoas INTEGER,status VARCHAR)
LANGUAGE SQL AS $$
 SELECT f.id,f.cliente_id,
   (SELECT COUNT(*) FROM filas_espera x WHERE x.restaurante_id=f.restaurante_id AND x.status='AGUARDANDO' AND x.entrada_em<=f.entrada_em),
   f.pessoas,f.status
 FROM filas_espera f
 WHERE f.restaurante_id=p_restaurante_id AND (p_fila_id IS NULL OR f.id=p_fila_id) AND f.status='AGUARDANDO'
 ORDER BY f.entrada_em;
$$;

CREATE OR REPLACE FUNCTION fn_chamar_proximo(p_restaurante_id INTEGER)
RETURNS TABLE(id INTEGER,cliente_id INTEGER,pessoas INTEGER,status VARCHAR)
LANGUAGE plpgsql AS $$
DECLARE v_id INTEGER;
BEGIN
 SELECT f.id INTO v_id FROM filas_espera f
 WHERE f.restaurante_id=p_restaurante_id AND f.status='AGUARDANDO'
 ORDER BY f.entrada_em LIMIT 1;
 IF v_id IS NULL THEN RETURN; END IF;
 UPDATE filas_espera SET status='CHAMADO' WHERE filas_espera.id=v_id;
 RETURN QUERY SELECT f.id,f.cliente_id,f.pessoas,f.status FROM filas_espera f WHERE f.id=v_id;
END $$;

CREATE OR REPLACE FUNCTION fn_buscar_cardapio(p_restaurante_id INTEGER,p_termo TEXT,p_disponivel BOOLEAN)
RETURNS TABLE(id INTEGER,nome VARCHAR,descricao TEXT,preco NUMERIC,disponivel BOOLEAN)
LANGUAGE SQL AS $$
 SELECT c.id,c.nome,c.descricao,c.preco,c.disponivel FROM cardapios c
 WHERE c.restaurante_id=p_restaurante_id AND (p_disponivel IS NULL OR c.disponivel=p_disponivel)
   AND (p_termo IS NULL OR c.nome ILIKE '%'||p_termo||'%' OR c.descricao ILIKE '%'||p_termo||'%')
 ORDER BY c.nome;
$$;

CREATE OR REPLACE FUNCTION fn_promocoes_ativas(p_restaurante_id INTEGER)
RETURNS TABLE(id INTEGER,restaurante_id INTEGER,titulo VARCHAR,descricao TEXT,percentual_desconto NUMERIC,inicio TIMESTAMP,fim TIMESTAMP)
LANGUAGE SQL AS $$
 SELECT p.id,p.restaurante_id,p.titulo,p.descricao,p.percentual_desconto,p.inicio,p.fim
 FROM promocoes p WHERE p.ativa AND CURRENT_TIMESTAMP BETWEEN p.inicio AND p.fim
 AND (p_restaurante_id IS NULL OR p.restaurante_id=p_restaurante_id)
 ORDER BY p.fim;
$$;

CREATE OR REPLACE FUNCTION fn_resumo_avaliacoes(p_restaurante_id INTEGER)
RETURNS TABLE(media NUMERIC,total BIGINT,nota_5 BIGINT,nota_4 BIGINT,nota_3 BIGINT,nota_2 BIGINT,nota_1 BIGINT)
LANGUAGE SQL AS $$
 SELECT ROUND(COALESCE(AVG(nota),0)::numeric,2),COUNT(*),
 COUNT(*) FILTER(WHERE nota=5),COUNT(*) FILTER(WHERE nota=4),COUNT(*) FILTER(WHERE nota=3),
 COUNT(*) FILTER(WHERE nota=2),COUNT(*) FILTER(WHERE nota=1)
 FROM avaliacoes WHERE restaurante_id=p_restaurante_id;
$$;

CREATE OR REPLACE FUNCTION fn_relatorio_ocupacao(p_restaurante_id INTEGER,p_inicio TIMESTAMP,p_fim TIMESTAMP)
RETURNS TABLE(dia DATE,total_reservas BIGINT,confirmadas BIGINT,canceladas BIGINT,taxa_ocupacao NUMERIC)
LANGUAGE SQL AS $$
 SELECT d::date,
   COUNT(r.id),COUNT(r.id) FILTER(WHERE r.status IN('CONFIRMADA','CONCLUIDA')),
   COUNT(r.id) FILTER(WHERE r.status='CANCELADA'),
   ROUND(CASE WHEN (SELECT COUNT(*) FROM mesas m WHERE m.restaurante_id=p_restaurante_id AND m.ativa)=0 THEN 0
   ELSE COUNT(r.id) FILTER(WHERE r.status IN('CONFIRMADA','CONCLUIDA'))::numeric /
   (SELECT COUNT(*) FROM mesas m WHERE m.restaurante_id=p_restaurante_id AND m.ativa)*100 END,2)
 FROM generate_series(date_trunc('day',p_inicio),date_trunc('day',p_fim),INTERVAL '1 day') d
 LEFT JOIN reservas r ON r.restaurante_id=p_restaurante_id AND r.data_reserva>=d AND r.data_reserva<d+INTERVAL '1 day'
 GROUP BY d ORDER BY d;
$$;

CREATE OR REPLACE FUNCTION fn_relatorio_resumo(p_restaurante_id INTEGER,p_inicio TIMESTAMP,p_fim TIMESTAMP)
RETURNS TABLE(total_reservas BIGINT,confirmadas BIGINT,canceladas BIGINT,no_show BIGINT,media_avaliacao NUMERIC,total_avaliacoes BIGINT)
LANGUAGE SQL AS $$
 SELECT COUNT(r.id),COUNT(r.id) FILTER(WHERE r.status IN('CONFIRMADA','CONCLUIDA')),
 COUNT(r.id) FILTER(WHERE r.status='CANCELADA'),
 COUNT(r.id) FILTER(WHERE r.status='CANCELADA' AND r.data_reserva<CURRENT_TIMESTAMP),
 (SELECT ROUND(COALESCE(AVG(a.nota),0)::numeric,2) FROM avaliacoes a WHERE a.restaurante_id=p_restaurante_id),
 (SELECT COUNT(*) FROM avaliacoes a WHERE a.restaurante_id=p_restaurante_id)
 FROM reservas r WHERE r.restaurante_id=p_restaurante_id AND r.data_reserva BETWEEN p_inicio AND p_fim;
$$;
