from persistence.db import get_coonection

class Trip:
    def __init__(self, name:str, city:str, latitude:float, longitude:float):
        self.name = name
        self.city = city
        self.latitude = latitude
        self.longitude = longitude


    def get_all():
        try:
            connection = get_coonection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute('SELECT id, name, city, latitude, longitude FROM trip')
            return cursor.fetchall() # Devuelve una lista de diccionarios con los datos de los viajes
        except Exception as ex:
            print(ex)
        finally:
            cursor.close()
            connection.close()

    def save(self):
        try:
            connection = get_coonection()
            cursor = connection.cursor()
            sql ='INSERT INTO trip (name, city, latitude, longitude) VALUES (%s, %s, %s, %s)'
            cursor.execute(sql, (self.name, self.city, self.latitude, self.longitude))
            connection.commit() # Guarda los cambios en la base de datos
            return cursor.lastrowid # Devuelve el ID del nuevo viaje insertado, el ultimo ID generado por la base de datos
        except Exception as ex:
            print(ex)
        finally:
            cursor.close()
            connection.close()

       










