import sys
import mariadb

db_config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'lojinha',
    'password': '1324',
    'database': 'mensagem'
}

def conection():
    try:
        return mariadb.connect(**db_config)
    except mariadb.Error as e:
        print(f"Error connecting to MariaDB Platform: {e}")
        sys.exit(1)
