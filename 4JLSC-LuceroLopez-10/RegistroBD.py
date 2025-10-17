from ConexionBD import ConexionBD

class RegistroBD:
    """Clase para consultar a MYsql utilizando conexion"""

    def __init__(self, host , port, user, password, database):
        self.conexion_obj = ConexionBD(host, port, user, password, database)

    def getRegistro(self): 
        sql = """SELECT Id, Nombre As Nombres, Apellidos, Edad, Estatura, Telefono, Genero FROM registro ORDER BY Id DESC;"""
        conexion = None
        cursor = resultados =[]

        try:
            conexion = self.conexion_obj.conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(sql)
            for fila in cursor:
                resultados.append(fila)
        finally:
            if cursor:
                try:
                        cursor.close()
                except Exception:
                            pass
                if conexion:
                    try:
                        conexion.close()
                    except Exception:
                        pass
        return resultados
    def buscarUsuarios (self, filtros: str):
        sql = """SELECT Id, Nombre AS Nombres, Apellidos, Edad, Estatura, Telefono, Genero FROM registro WHERE Nombre LIKE %s OR Apellidos LIKE %s OR Telefono LIKE %s ORDER BY Id DESC;"""
        valor_a_buscar = f"%{filtros}%"
        conexion = None
        cursor = None
        resultados = []
        try:
           conexion = self.conexion_obj.conectar()
           cursor = conexion.cursor(dictionary=True)
           cursor.execute(sql, (valor_a_buscar, valor_a_buscar, valor_a_buscar))
           for fila in cursor:
            resultados.append(fila)
        finally:
           if cursor:
              try:
                 cursor.close()
              except Exception:
                 pass
           if conexion:
              try:
                conexion.close()
              except Exception:
                 pass
        return resultados
