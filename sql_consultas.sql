-- 2.1 Qual é o percentual de mensagens que cada usuário recebe?
SELECT cx.UsuID, COUNT(DISTINCT cx.MsgID) as quanti, ROUND(100.0 * COUNT(DISTINCT cx.MsgID)/ SUM(COUNT(DISTINCT cx.MsgID)) OVER (), 2) AS percentual
FROM CaixaMensagem cx 
JOIN mensagem m ON cx.MsgID = m.MsgID 
WHERE m.remetente <> cx.UsuID 
GROUP BY cx.UsuID ORDER BY quanti DESC;

-- 2.2  Quais usuários tem mais amigos?
SELECT u.UsuID, u.NomePerfil, COUNT(*) AS amizades
FROM(
    SELECT amigo1ID FROM amigos
    WHERE status = "Amigos"
    UNION ALL 
    SELECT amigo2ID FROM amigos
    WHERE status = "Amigos"
) a
JOIN usuarios u on u.UsuID = a.amigo1ID
GROUP BY u.UsuID
ORDER BY amizades DESC
LIMIT 1;

-- 2.3 Indicar a quantidade de usuários em cada grupo
SELECT g.NomeGrupo, COUNT(ug.UsuID) AS pessoas
FROM grupos g 
JOIN UsuGrupo ug ON g.GrupoID = ug.GrupoID
WHERE g.status = "Ativo"
GROUP BY g.NomeGrupo
ORDER BY pessoas DESC;

-- 2.4 Listar os usuários com mais de 3 denúncias
SELECT u.UsuID, u.NomePerfil, COUNT(d.denunciado) as quanti
FROM usuarios u 
JOIN denuncia d ON d.denunciado = u.UsuID
GROUP BY u.UsuID, u.NomePerfil
HAVING quanti > 3
ORDER BY quanti DESC;

-- 2.5 Indicar os motivos mais comuns pelos quais as pessoas são denunciadas.
SELECT motivo, COUNT(DISTINCT motivo) AS quantidade
FROM denuncia
WHERE GrDenunciado IS NULL
GROUP BY motivo
ORDER BY quantidade DESC;

-- 2.6 Indicar os usuários que estão em mais grupos (ordenar por quantidade de grupos e nome)
SELECT ug.UsuID, u.NomePerfil, COUNT(g.GrupoID) as Qgrupos
FROM grupos g
JOIN UsuGrupo ug ON g.GrupoID = ug.GrupoID
JOIN usuarios u ON ug.UsuID = u.UsuID
GROUP BY UsuID
ORDER BY Qgrupos DESC;

-- 2.7 Qual usuário está há mais tempo sem enviar mensagens?
SELECT remetente, MAX(criado) AS tempo
FROM mensagem
GROUP BY remetente
ORDER BY tempo ASC
LIMIT 1;

-- 2.8 Excluir automaticamente do sistema mensagens que ambos os usu´arios removeram de sua caixa de mensagens
CREATE TRIGGER deleta_mensagem 
AFTER UPDATE ON CaixaMensagem
FOR EACH ROW 
BEGIN
    IF NEW.status = 'Apagada' AND NOT (OLD.status <=> 'Apagada') THEN
        IF NOT EXISTS (
            SELECT 1
            FROM CaixaMensagem
            WHERE MsgID = NEW.MsgID
                AND NOT (status <=> 'Apagada')
        ) THEN
            DELETE FROM mensagem WHERE MsgID = NEW.MsgID;
        END IF;
    END IF;
END//
DELIMITER //

-- 2.9 Indicar quantas mensagens um determinado usuário enviou ou recebeu durante um determinado período.
SELECT u.UsuID, u.NomePerfil, COUNT(DISTINCT m.MsgID) as quantidade
FROM mensagem m
LEFT JOIN CaixaMensagem cx ON cx.MsgID = m.MsgID AND cx.UsuID = 7
JOIN usuarios u ON u.UsuID = 7
WHERE (m.remetente = 7 or cx.UsuID = 7) 
    AND m.criado < '2026-11-17'
    AND m.criado >= '2026-11-16';


-- Usuarios no banco de dados para a conexão de Adm e de Usuario:
create user 'adm'@'localhost' identified by 'senhaAdm';
create user 'usuario'@'localhost' identified by 'senhaUsu';


grant all provileges on mensagem.* to 'adm'@'localhost';

grant all privileges on mensagem.CaixaMensagem to 'usuario'@'localhost';
grant all privileges on mensagem.UsuGrupo to 'usuario'@'localhost';
grant all privileges on mensagem.mensagem to 'usuario'@'localhost';
grant all privileges on mensagem.usuarios to 'usuario'@'localhost';
grant all privileges on mensagem.grupos to 'usuario'@'localhost';
grant select, insert on mensagem.denuncia to 'usuario'@'localhost';
grant select, insert, update on mensagem.amigos to 'usuario'@'localhost';


