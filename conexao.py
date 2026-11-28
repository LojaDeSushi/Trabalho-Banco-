import sys
import mariadb

db_config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'lojinha',
    'password': '1324',
    'database': 'mensagem'
}

db_usu_config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'usuario',
    'password': 'senhaUsu',
    'database': 'mensagem'
}

db_adm_config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'adm',
    'password': 'senhaAdm',
    'database': 'mensagem'

}

def conection():
    try:
        return mariadb.connect(**db_config)
    except mariadb.Error as e:
        print(f"Error connecting to MariaDB Platform: {e}")
        sys.exit(1)

def conectionAdm():
    try:
        return mariadb.connect(**db_adm_config)
    except mariadb.Error as e:
        print(f"Error connecting to MariaDB Platform: {e}")
        sys.exit(1)

def conectionUsu():
    try:
        return mariadb.connect(**db_usu_config)
    except mariadb.Error as e:
        print(f"Error connecting to MariaDB Platform: {e}")
        sys.exit(1)