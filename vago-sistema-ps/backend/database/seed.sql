-- Dados mínimos para testar a API e o frontend.
INSERT INTO restaurantes(nome,endereco,telefone,categoria)
SELECT 'VAGO Grill','Rua Central, 100','(31) 99999-0000','Brasileira'
WHERE NOT EXISTS (SELECT 1 FROM restaurantes WHERE nome='VAGO Grill');

INSERT INTO restaurantes(nome,endereco,telefone,categoria)
SELECT 'VAGO Massa','Avenida Brasil, 200','(31) 98888-0000','Italiana'
WHERE NOT EXISTS (SELECT 1 FROM restaurantes WHERE nome='VAGO Massa');

INSERT INTO clientes(nome,email,telefone)
SELECT 'Cliente Teste','cliente@teste.com','(31) 97777-0000'
WHERE NOT EXISTS (SELECT 1 FROM clientes WHERE email='cliente@teste.com');

INSERT INTO mesas(restaurante_id,numero,capacidade)
SELECT r.id,v.numero,v.capacidade FROM restaurantes r
CROSS JOIN (VALUES (1,2),(2,4),(3,6)) v(numero,capacidade)
WHERE r.nome='VAGO Grill'
AND NOT EXISTS (SELECT 1 FROM mesas m WHERE m.restaurante_id=r.id AND m.numero=v.numero);

INSERT INTO mesas(restaurante_id,numero,capacidade)
SELECT r.id,v.numero,v.capacidade FROM restaurantes r
CROSS JOIN (VALUES (1,2),(2,4),(3,6)) v(numero,capacidade)
WHERE r.nome='VAGO Massa'
AND NOT EXISTS (SELECT 1 FROM mesas m WHERE m.restaurante_id=r.id AND m.numero=v.numero);

INSERT INTO cardapios(restaurante_id,nome,descricao,preco)
SELECT r.id,'Hambúrguer VAGO','Pão, carne, queijo e molho da casa',29.90
FROM restaurantes r WHERE r.nome='VAGO Grill'
AND NOT EXISTS (SELECT 1 FROM cardapios c WHERE c.restaurante_id=r.id AND c.nome='Hambúrguer VAGO');

INSERT INTO cardapios(restaurante_id,nome,descricao,preco)
SELECT r.id,'Massa da Casa','Massa artesanal com molho de tomate',34.90
FROM restaurantes r WHERE r.nome='VAGO Massa'
AND NOT EXISTS (SELECT 1 FROM cardapios c WHERE c.restaurante_id=r.id AND c.nome='Massa da Casa');
