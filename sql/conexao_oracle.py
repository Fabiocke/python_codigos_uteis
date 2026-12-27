# função para gerar uma conexão com um banco oracle
        
import cx_Oracle

def connect(host, port, service_name, user, password):
    dsn_tns = cx_Oracle.makedsn(host, port, service_name=service_name)
    return cx_Oracle.connect(user=user, password=password, dsn=dsn_tns, encoding = "UTF-8", nencoding = "UTF-8")
